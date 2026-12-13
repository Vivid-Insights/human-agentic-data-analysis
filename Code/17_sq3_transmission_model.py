"""Step 4, sub-question 3: Ross-Macdonald model per region, calibrated to regional prevalence, with two levers.

SUPERSEDED (2026-12-11) by 18_sq3_scenarios.py. With even biting, calibration to prevalence puts R close to 1 in
every region, so any substantial lever sends the model to zero; kept as the record of that first run.

Run with:  cd Code && uv run python 17_sq3_transmission_model.py
           (after 12_sq1_logistic.py, 14_sq2_regional_ci.py and 15_fig7_sq3_levers_by_region.py)

Reads   outputs/data/analysis.parquet          the 7,053 children (group shares per region)
        outputs/tables/sq1_coefficients.csv    adjusted log odds ratios for IRS and finished roof, cluster-robust SEs
        outputs/tables/sq2_regional_ci.csv     weighted regional prevalence and 95% CI (calibration targets)
        outputs/tables/sq3_region_levers.csv   national share of children under a finished roof (roof scenario target)
Writes  outputs/tables/sq3_model_results.csv   per region and side: prevalence and reproduction numbers, central and range
        outputs/tables/sq3_model_shares.csv    group shares per region before and under each scenario
        outputs/tables/sq3_model_curves.csv    time paths for three regions chosen by a fixed rule
        outputs/tables/sq3_model_log.txt       checks and summary

Model (Smith & McKenzie 2004, as in Smith et al. 2012 Box 7), four groups i = (sprayed, finished roof):
    dx_i/dt = eps_i * m a b z (1 - x_i) - r x_i
    dz/dt   = a c (sum_i w_i eps_i^s x_i) (exp(-g v) - z) - g z
s = 1: protection acts on both sides of the cycle (main); s = 0: child side only (lower bound).
eps_i = eps_IRS^sprayed * eps_roof^roof, taken as the adjusted odds ratios (at equilibrium the odds ratio
between groups equals the exposure ratio). Calibrating m to the regional prevalence leaves the equilibrium
depending only on K = a c / g and the two eps; b, r, v only set the speed of the curves.

Working variables: u = m a b z / r (force of infection on an unprotected child, in units of the recovery rate);
theta = m a b exp(-g v) / r. Then x_i = eps_i u / (1 + eps_i u), z = exp(-gv) K X / (K X + 1) with
X = sum w_i eps_i^s x_i, u = theta K X / (K X + 1), and R = theta K sum_i w_i eps_i^(s+1).

Seed 20261211; 2,000 draws.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.stats import t as tdist

sys.stdout.reconfigure(encoding="utf-8")

CODE = Path(__file__).resolve().parent
TABLES = CODE / "outputs" / "tables"
DATA = CODE / "outputs" / "data" / "analysis.parquet"
OUT_RESULTS = TABLES / "sq3_model_results.csv"
OUT_SHARES = TABLES / "sq3_model_shares.csv"
OUT_CURVES = TABLES / "sq3_model_curves.csv"
OUT_LOG = TABLES / "sq3_model_log.txt"

SEED = 20261211
N_DRAWS = 2000
IRS_TARGET = 0.90            # Uganda plan, Strategy 1.1: at least 90% of the population at risk protected (p. 38)
CENTRAL = dict(a=0.3, b=0.5, c=0.5, g=0.1, v=10.0, r=0.01)   # Smith & McKenzie (2004); v = midpoint of 5-15
RANGE_A = (0.01, 0.5)        # Mandal et al. (2011), Table 4
RANGE_G = (0.05, 0.5)        # Mandal et al. (2011), Table 4
DF_SQ2 = 324                 # design degrees of freedom used for the sub-question 2 intervals
CURVE_DAYS = 3 * 365
REGIONS = {1: "Kampala", 2: "South Buganda", 3: "North Buganda", 4: "Busoga", 5: "Bukedi", 6: "Bugisu",
           7: "Teso", 8: "Karamoja", 9: "Lango", 10: "Acholi", 11: "West Nile", 12: "Bunyoro",
           13: "Tooro", 14: "Ankole", 15: "Kigezi"}
GROUPS = [(0, 0), (0, 1), (1, 0), (1, 1)]        # (sprayed, finished roof)
SCENARIOS = ["current", "irs90", "roof_national", "combined"]
SIDES = {"both": 1, "child": 0}

LOG: list[str] = []


def log(*parts) -> None:
    line = " ".join(str(p) for p in parts)
    print(line)
    LOG.append(line)


# ---------------------------------------------------------------- inputs

def group_shares(d: pd.DataFrame) -> pd.DataFrame:
    """Weighted share of children in each (sprayed, roof) group per region, over children with both known."""
    d = d[d["hv253"].notna() & d["roof_finished"].notna()].assign(w=d["hv005"] / 1e6)
    rows = []
    for code, g in d.groupby("hv024"):
        tot = g["w"].sum()
        row = {"hv024": code, "region": REGIONS[code], "children": len(g)}
        for irs, roof in GROUPS:
            sel = (g["hv253"] == irs) & (g["roof_finished"] == roof)
            row[f"w{irs}{roof}"] = g.loc[sel, "w"].sum() / tot
            row[f"n{irs}{roof}"] = int(sel.sum())
        rows.append(row)
    return pd.DataFrame(rows)


def raise_share(w: np.ndarray, lever: int, target: float) -> np.ndarray:
    """Move children at random into the protected level of one lever (0 = spraying, 1 = roof) until its share
    reaches target, independently of the other lever. w is ordered as GROUPS."""
    w = w.copy()
    on = [i for i, gr in enumerate(GROUPS) if gr[lever] == 1]
    off = [i for i, gr in enumerate(GROUPS) if gr[lever] == 0]
    share = w[on].sum()
    if share >= target:
        return w
    f = (target - share) / (1 - share)
    for i_off in off:
        partner = [j for j in on if all(GROUPS[j][k] == GROUPS[i_off][k] for k in range(2) if k != lever)][0]
        moved = f * w[i_off]
        w[i_off] -= moved
        w[partner] += moved
    return w


def scenario_shares(w: np.ndarray, roof_target: float) -> dict[str, np.ndarray]:
    return {"current": w,
            "irs90": raise_share(w, 0, IRS_TARGET),
            "roof_national": raise_share(w, 1, roof_target),
            "combined": raise_share(raise_share(w, 0, IRS_TARGET), 1, roof_target)}


def eps_vector(e_irs: float, e_roof: float) -> np.ndarray:
    return np.array([e_irs ** s * e_roof ** rf for s, rf in GROUPS])


# ---------------------------------------------------------------- equilibrium

def x_groups(u: float, eps: np.ndarray) -> np.ndarray:
    return eps * u / (1 + eps * u)


def calibrate(target: float, w: np.ndarray, eps: np.ndarray, K: float, s: int) -> float:
    """theta such that the equilibrium mean prevalence sum w_i x_i equals target."""
    u = brentq(lambda u: float(w @ x_groups(u, eps)) - target, 1e-12, 1e9, xtol=1e-14, rtol=1e-12)
    X = float(w @ (eps ** s * x_groups(u, eps)))
    return u * (K * X + 1) / (K * X)


def repro(theta: float, w: np.ndarray, eps: np.ndarray, K: float, s: int) -> float:
    return theta * K * float(w @ eps ** (s + 1))


def equilibrium(theta: float, w: np.ndarray, eps: np.ndarray, K: float, s: int) -> float:
    """Mean prevalence at the endemic equilibrium, or 0 if R <= 1."""
    if repro(theta, w, eps, K, s) <= 1:
        return 0.0

    def f(u):
        X = float(w @ (eps ** s * x_groups(u, eps)))
        return theta * K * X / (K * X + 1) - u

    u = brentq(f, 1e-12, theta + 1, xtol=1e-14, rtol=1e-12)
    return float(w @ x_groups(u, eps))


def run_region(target: float, w: np.ndarray, eps: np.ndarray, K: float, s: int, roof_target: float) -> dict:
    theta = calibrate(target, w, eps, K, s)
    out = {"R0_no_levers": theta * K}
    for name, ws in scenario_shares(w, roof_target).items():
        out[f"prev_{name}"] = equilibrium(theta, ws, eps, K, s)
        out[f"Rc_{name}"] = repro(theta, ws, eps, K, s)
    return out


# ---------------------------------------------------------------- dynamics (central parameters)

def simulate(target: float, w: np.ndarray, w_new: np.ndarray, eps: np.ndarray, s: int, days: int) -> pd.DataFrame:
    p = CENTRAL
    K = p["a"] * p["c"] / p["g"]
    P = np.exp(-p["g"] * p["v"])
    theta = calibrate(target, w, eps, K, s)
    m = theta * p["r"] / (p["a"] * p["b"] * P)
    u0 = brentq(lambda u: float(w @ x_groups(u, eps)) - target, 1e-12, 1e9, xtol=1e-14)
    x0 = x_groups(u0, eps)
    X0 = float(w @ (eps ** s * x0))
    z0 = P * K * X0 / (K * X0 + 1)
    # children switching group at t = 0 carry their old infection status (exact, as dx_i/dt is linear in x_i given z)
    x_start = mixed_start(w, w_new, x0)

    def rhs(t, y):
        x, z = y[:4], y[4]
        dx = eps * m * p["a"] * p["b"] * z * (1 - x) - p["r"] * x
        dz = p["a"] * p["c"] * float(w_new @ (eps ** s * x)) * (P - z) - p["g"] * z
        return np.append(dx, dz)

    t_eval = np.arange(0, days + 1, 5.0)
    sol = solve_ivp(rhs, (0, days), np.append(x_start, z0), t_eval=t_eval, rtol=1e-9, atol=1e-12, method="LSODA")
    prev = w_new @ sol.y[:4]
    return pd.DataFrame({"day": sol.t, "children_infected": prev, "mosquitoes_infectious": sol.y[4]})


def mixed_start(w: np.ndarray, w_new: np.ndarray, x0: np.ndarray) -> np.ndarray:
    """Infection share in each new group at t = 0, from the flows that raise_share produces.
    Flows go from (0, r) to (1, r) for spraying and from (s, 0) to (s, 1) for roofs; done by recomputing them."""
    # recover the two fractions from the marginals
    f_irs = 0.0
    s_old, s_new = w[2] + w[3], w_new[2] + w_new[3]
    if s_new > s_old + 1e-15:
        f_irs = (s_new - s_old) / (1 - s_old)
    r_old, r_new = w[1] + w[3], w_new[1] + w_new[3]
    f_roof = 0.0
    if r_new > r_old + 1e-15:
        f_roof = (r_new - r_old) / (1 - r_old)
    mass = np.zeros(4)
    infected = np.zeros(4)
    idx = {gr: i for i, gr in enumerate(GROUPS)}
    for (irs, roof), i in idx.items():
        for new_irs, p_irs in ([(1, 1.0)] if irs == 1 else [(1, f_irs), (0, 1 - f_irs)]):
            for new_roof, p_roof in ([(1, 1.0)] if roof == 1 else [(1, f_roof), (0, 1 - f_roof)]):
                j = idx[(new_irs, new_roof)]
                mass[j] += w[i] * p_irs * p_roof
                infected[j] += w[i] * p_irs * p_roof * x0[i]
    assert np.allclose(mass, w_new, atol=1e-12), (mass, w_new)
    return np.where(mass > 0, infected / np.where(mass > 0, mass, 1), 0.0)


# ---------------------------------------------------------------- main

def main() -> None:
    d = pd.read_parquet(DATA)
    shares = group_shares(d)
    pop = d.assign(w=d["hv005"] / 1e6).groupby("hv024")["w"].sum().rename("pop_weight")
    ci = pd.read_csv(TABLES / "sq2_regional_ci.csv")[["hv024", "pct", "ci_low", "ci_high"]]
    reg = shares.merge(ci, on="hv024", validate="one_to_one").merge(pop, left_on="hv024", right_index=True)
    reg = reg.sort_values("hv024").reset_index(drop=True)
    assert len(reg) == 15
    coef = pd.read_csv(TABLES / "sq1_coefficients.csv").set_index("term")
    b_irs, se_irs = coef.loc["IRS: yes", ["coef", "se"]]
    b_roof, se_roof = coef.loc["Finished roof", ["coef", "se"]]
    levers = pd.read_csv(TABLES / "sq3_region_levers.csv")
    roof_target = float(levers.loc[levers["region"] == "All regions", "pct_finished_roof"].iloc[0]) / 100
    W = reg[[f"w{i}{r}" for i, r in GROUPS]].to_numpy()

    log(f"eps_IRS = {np.exp(b_irs):.4f} (log OR {b_irs:.4f}, SE {se_irs:.4f}); "
        f"eps_roof = {np.exp(b_roof):.4f} (log OR {b_roof:.4f}, SE {se_roof:.4f})")
    log(f"roof target (national weighted share) = {roof_target:.4f}; IRS target = {IRS_TARGET}")
    log(f"children with known spraying and roof: {reg['children'].sum():,}")

    # shares table
    srows = []
    for k, row in reg.iterrows():
        for name, ws in scenario_shares(W[k], roof_target).items():
            srows.append({"region": row["region"], "scenario": name, "sprayed": ws[2] + ws[3],
                          "finished_roof": ws[1] + ws[3], **{f"w_{i}{r}": ws[j] for j, (i, r) in enumerate(GROUPS)}})
    pd.DataFrame(srows).to_csv(OUT_SHARES, index=False)

    # central run
    eps_c = eps_vector(np.exp(b_irs), np.exp(b_roof))
    K_c = CENTRAL["a"] * CENTRAL["c"] / CENTRAL["g"]
    central = {}
    for side, s in SIDES.items():
        for k, row in reg.iterrows():
            central[(row["region"], side)] = run_region(row["pct"] / 100, W[k], eps_c, K_c, s, roof_target)

    # draws
    rng = np.random.default_rng(SEED)
    q = tdist.ppf(0.975, DF_SQ2)
    lg = lambda p: np.log(p / (1 - p))
    se_logit = (lg(reg["ci_high"] / 100) - lg(reg["ci_low"] / 100)) / (2 * q)
    a = rng.uniform(*RANGE_A, N_DRAWS)
    g = rng.uniform(*RANGE_G, N_DRAWS)
    K = a * CENTRAL["c"] / g
    e_irs = np.exp(rng.normal(b_irs, se_irs, N_DRAWS))
    e_roof = np.exp(rng.normal(b_roof, se_roof, N_DRAWS))
    zlog = rng.normal(size=(N_DRAWS, len(reg)))
    targets = 1 / (1 + np.exp(-(lg(reg["pct"].to_numpy() / 100) + zlog * se_logit.to_numpy())))
    draws = {}
    for side, s in SIDES.items():
        for k, row in reg.iterrows():
            draws[(row["region"], side)] = pd.DataFrame(
                [run_region(targets[n, k], W[k], eps_vector(e_irs[n], e_roof[n]), K[n], s, roof_target)
                 for n in range(N_DRAWS)])
    # national: population-weighted over regions, per draw
    popw = (reg["pop_weight"] / reg["pop_weight"].sum()).to_numpy()
    rows = []
    for side in SIDES:
        for k, row in reg.iterrows():
            c, dr = central[(row["region"], side)], draws[(row["region"], side)]
            out = {"region": row["region"], "side": side, "observed_pct": row["pct"]}
            for key in c:
                scale = 100 if key.startswith("prev") else 1
                out[key] = c[key] * scale
                out[f"{key}_lo"] = dr[key].quantile(0.025) * scale
                out[f"{key}_hi"] = dr[key].quantile(0.975) * scale
            for sc in SCENARIOS[1:]:
                ch = (dr[f"prev_{sc}"] - dr["prev_current"]) * 100
                out[f"change_{sc}"] = (c[f"prev_{sc}"] - c["prev_current"]) * 100
                out[f"change_{sc}_lo"], out[f"change_{sc}_hi"] = ch.quantile(0.025), ch.quantile(0.975)
            rows.append(out)
        nat = {"region": "All regions", "side": side,
               "observed_pct": float(popw @ reg["pct"].to_numpy())}
        for sc in SCENARIOS:
            cvals = np.array([central[(r, side)][f"prev_{sc}"] for r in reg["region"]]) * 100
            dvals = np.column_stack([draws[(r, side)][f"prev_{sc}"] for r in reg["region"]]) @ popw * 100
            nat[f"prev_{sc}"] = float(popw @ cvals)
            nat[f"prev_{sc}_lo"], nat[f"prev_{sc}_hi"] = np.quantile(dvals, [0.025, 0.975])
        rows.append(nat)
    res = pd.DataFrame(rows)
    res.to_csv(OUT_RESULTS, index=False)

    # ---------------- checks
    log("\nChecks")
    # 1. calibration reproduces the target
    for side, s in SIDES.items():
        err = max(abs(central[(r, side)]["prev_current"] * 100 - p) for r, p in zip(reg["region"], reg["pct"]))
        log(f"  [{side}] max |model current prevalence - observed| = {err:.2e} percentage points")
    # 2. homogeneous population: R = (1 + K x) / (1 - x)
    x = 0.2
    th = calibrate(x, np.array([1.0, 0, 0, 0]), np.ones(4), K_c, 1)
    log(f"  homogeneous check: R = {repro(th, np.array([1.0, 0, 0, 0]), np.ones(4), K_c, 1):.6f} "
        f"vs (1 + Kx)/(1 - x) = {(1 + K_c * x) / (1 - x):.6f}")
    # 3. within-region odds ratio between groups equals eps
    k8 = int(reg.index[reg["region"] == "Karamoja"][0])
    u = brentq(lambda u: float(W[k8] @ x_groups(u, eps_c)) - reg.loc[k8, "pct"] / 100, 1e-12, 1e9)
    xg = x_groups(u, eps_c)
    odds = xg / (1 - xg)
    log(f"  model OR sprayed vs not (unfinished roof) = {odds[2] / odds[0]:.4f}; roof = {odds[1] / odds[0]:.4f}")
    # 4. simulation reaches the analytic equilibrium
    for name in ("current", "combined"):
        ws = scenario_shares(W[k8], roof_target)[name]
        sim = simulate(reg.loc[k8, "pct"] / 100, W[k8], ws, eps_c, 1, 20 * 365)
        log(f"  Karamoja {name}: simulated prevalence after 20 years {100 * sim['children_infected'].iloc[-1]:.4f}% "
            f"vs equilibrium {100 * central[('Karamoja', 'both')][f'prev_{name}']:.4f}%")

    # ---------------- curves for three regions, chosen by a rule fixed before running
    by_prev = reg.sort_values("pct").reset_index(drop=True)
    chosen = [by_prev.iloc[-1]["region"],                                   # highest prevalence
              reg.assign(sp=W[:, 2] + W[:, 3]).sort_values("sp").iloc[-1]["region"],   # highest current spraying
              by_prev.iloc[len(by_prev) // 2]["region"]]                    # median prevalence
    log(f"\nCurve regions (highest prevalence, highest spraying, median prevalence): {chosen}")
    crows = []
    for rname in chosen:
        k = int(reg.index[reg["region"] == rname][0])
        for sc, ws in scenario_shares(W[k], roof_target).items():
            sim = simulate(reg.loc[k, "pct"] / 100, W[k], ws, eps_c, 1, CURVE_DAYS)
            crows.append(sim.assign(region=rname, scenario=sc))
    pd.concat(crows).to_csv(OUT_CURVES, index=False)

    # ---------------- summary
    log("\nCentral (a = 0.3, c = 0.5, g = 0.1) with 2.5-97.5 percentile range of draws")
    pd.set_option("display.width", 250)
    for side in SIDES:
        t = res[res["side"] == side]
        cols = ["region", "observed_pct", "prev_irs90", "prev_roof_national", "prev_combined",
                "Rc_current", "Rc_current_lo", "Rc_current_hi", "Rc_combined", "R0_no_levers"]
        log(f"\n[{side}]\n" + t[cols].round(2).to_string(index=False))
    OUT_LOG.write_text("\n".join(LOG), encoding="utf-8")


if __name__ == "__main__":
    main()
