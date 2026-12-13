"""Step 4, sub-question 3 (option C, agreed 2026-12-13): what if more homes were sprayed or had finished roofs.

Run with:  cd Code && uv run python 18_sq3_scenarios.py
           (after 12_sq1_logistic.py, 14_sq2_regional_ci.py and 15_fig7_sq3_levers_by_region.py)

Supersedes 17_sq3_transmission_model.py (even biting, which calibrated R close to 1 in every region).

Reads   outputs/data/analysis.parquet          the 7,053 children (group shares and counts per region)
        outputs/tables/sq1_coefficients.csv    adjusted log odds ratios for IRS and finished roof, cluster-robust SEs
        outputs/tables/sq2_regional_ci.csv     weighted regional prevalence and 95% CI (calibration targets)
        outputs/tables/sq3_region_levers.csv   national share of children under a finished roof (roof scenario target)
Writes  outputs/tables/sq3_scen_results.csv    per region, part and scenario: prevalence, change, reproduction numbers
        outputs/tables/sq3_scen_eps.csv        calibrated exposure factors for part A
        outputs/tables/sq3_scen_sensitivity.csv part A at alpha = 1 and 2 (central parameters)
        outputs/tables/sq3_scen_curves.csv     part A time paths for three regions chosen by a fixed rule
        outputs/tables/sq3_scen_log.txt        checks and summary

Four groups per region i = (sprayed, finished roof), weights w_i = weighted share of children.

Part B (no mosquito feedback): group odds = eps_i * O, eps = adjusted odds ratios, O set so the groups average to
the observed regional prevalence; a scenario re-weights the groups with O held fixed.

Part A (transmission, uneven biting, superinfection; Smith et al. 2007 describing Smith et al. 2005):
    biting weight s ~ Gamma(mean 1, variance alpha), independent of the levers; force on a child eps_i s H, H = m a b z
    recovery rho(h, r) = h / (exp(h / r) - 1)                     (Macdonald-Dietz, Smith et al. 2012 Box 6)
    group prevalence  P_i(u) = 1 - (1 + alpha eps_i u)^(-1/alpha),   u = H / r
    mosquito infection weights each child by eps_i s:  X = sum_i w_i eps_i E[s x_i(s)]
                      = sum_i w_i eps_i (1 - (1 + alpha eps_i u)^(-(1/alpha + 1)))
    dz/dt = a c X (exp(-g v) - z) - g z;   at equilibrium u = theta K X / (K X + 1),  theta = m a b exp(-g v) / r
    R = theta K (1 + alpha) sum_i w_i eps_i^2,   K = a c / g
alpha is derived (not typed in) from "20% of people receive 80% of all infections" (Smith et al. 2005, abstract).
eps_IRS and eps_roof are calibrated so that a logistic regression of the model's expected positives (sub-question 1
counts per region and group; region fixed effects + the two levers) returns the adjusted odds ratios.

Seed 20261213; 2,000 draws.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, root
from scipy.stats import gamma as gamma_dist
from scipy.stats import t as tdist

sys.stdout.reconfigure(encoding="utf-8")

CODE = Path(__file__).resolve().parent
TABLES = CODE / "outputs" / "tables"
DATA = CODE / "outputs" / "data" / "analysis.parquet"

SEED = 20261213
N_DRAWS = 2000
IRS_TARGET = 0.90            # Uganda plan, Strategy 1.1 (p. 38)
TOP_PEOPLE, TOP_SHARE = 0.20, 0.80   # Smith et al. (2005), abstract
CENTRAL = dict(a=0.3, b=0.5, c=0.5, g=0.1, v=10.0, r=0.01)   # Smith & McKenzie (2004); v = midpoint of 5-15
RANGE_A = (0.01, 0.5)        # Mandal et al. (2011), Table 4
RANGE_G = (0.05, 0.5)        # Mandal et al. (2011), Table 4
DF_SQ2 = 324
CURVE_DAYS = 3 * 365
N_BINS = 500                 # equal-probability bins of the biting distribution, for the curves only
SENSITIVITY_ALPHAS = [1.0, 2.0]
REGIONS = {1: "Kampala", 2: "South Buganda", 3: "North Buganda", 4: "Busoga", 5: "Bukedi", 6: "Bugisu",
           7: "Teso", 8: "Karamoja", 9: "Lango", 10: "Acholi", 11: "West Nile", 12: "Bunyoro",
           13: "Tooro", 14: "Ankole", 15: "Kigezi"}
GROUPS = [(0, 0), (0, 1), (1, 0), (1, 1)]        # (sprayed, finished roof)
SCENARIOS = ["current", "irs90", "roof_national", "combined"]

LOG: list[str] = []


def log(*parts) -> None:
    line = " ".join(str(p) for p in parts)
    print(line)
    LOG.append(line)


# ---------------------------------------------------------------- biting disparity

def top_share(alpha: float, q: float = TOP_PEOPLE) -> float:
    """Share of all infections received by the top q of people, gamma biting weights with mean 1, variance alpha."""
    k = 1 / alpha
    x = gamma_dist.ppf(1 - q, k, scale=1 / k)
    return gamma_dist.sf(x, k + 1, scale=1 / k)


def alpha_from_abstract() -> float:
    return brentq(lambda al: top_share(al) - TOP_SHARE, 0.05, 50, xtol=1e-12)


# ---------------------------------------------------------------- groups and scenarios

def group_table(d: pd.DataFrame) -> pd.DataFrame:
    d = d[d["hv253"].notna() & d["roof_finished"].notna()].assign(w=d["hv005"] / 1e6)
    rows = []
    for code, g in d.groupby("hv024"):
        tot = g["w"].sum()
        row = {"hv024": code, "region": REGIONS[code]}
        for irs, roof in GROUPS:
            sel = (g["hv253"] == irs) & (g["roof_finished"] == roof)
            row[f"w{irs}{roof}"] = g.loc[sel, "w"].sum() / tot
            row[f"n{irs}{roof}"] = int(sel.sum())
        rows.append(row)
    return pd.DataFrame(rows)


def raise_share(w: np.ndarray, lever: int, target: float) -> np.ndarray:
    """Move children at random into the protected level of one lever (0 = spraying, 1 = roof), independently of
    the other lever, until its share reaches target. Works row-wise on an (R, 4) array."""
    w = np.atleast_2d(w).astype(float).copy()
    on = [i for i, gr in enumerate(GROUPS) if gr[lever] == 1]
    share = w[:, on].sum(1)
    f = np.where(share < target, (target - share) / (1 - share), 0.0)
    for i_off, (s, rf) in enumerate(GROUPS):
        if (s, rf)[lever] == 0:
            partner = GROUPS.index((1, rf) if lever == 0 else (s, 1))
            moved = f * w[:, i_off]
            w[:, i_off] -= moved
            w[:, partner] += moved
    return w


def scenario_weights(W: np.ndarray, roof_target: float) -> dict[str, np.ndarray]:
    return {"current": W, "irs90": raise_share(W, 0, IRS_TARGET),
            "roof_national": raise_share(W, 1, roof_target),
            "combined": raise_share(raise_share(W, 0, IRS_TARGET), 1, roof_target)}


def eps_vector(e_irs: float, e_roof: float) -> np.ndarray:
    return np.array([e_irs ** s * e_roof ** rf for s, rf in GROUPS])


# ---------------------------------------------------------------- vectorised root finding

def bisect_log(f, lo, hi, n: int = 110) -> np.ndarray:
    """Root of an increasing function f (vectorised), by bisection on the log scale."""
    lo, hi = np.array(lo, float), np.array(hi, float)
    for _ in range(n):
        mid = np.sqrt(lo * hi)
        neg = f(mid) < 0
        lo, hi = np.where(neg, mid, lo), np.where(neg, hi, mid)
    return np.sqrt(lo * hi)


# ---------------------------------------------------------------- part B

def part_b(targets: np.ndarray, W: np.ndarray, eps: np.ndarray, scen: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
    R = len(targets)
    O = bisect_log(lambda o: (W * eps * o[:, None] / (1 + eps * o[:, None])).sum(1) - targets,
                   np.full(R, 1e-12), np.full(R, 1e12))
    p = eps * O[:, None] / (1 + eps * O[:, None])
    return {k: (ws * p).sum(1) for k, ws in scen.items()}


# ---------------------------------------------------------------- part A

def grp_prev(u, eps, al):
    return 1 - (1 + al * eps * u) ** (-1 / al)


def mos_w(u, eps, al):
    return eps * (1 - (1 + al * eps * u) ** (-(1 / al + 1)))


def calibrate_a(targets, W, eps, K, al):
    R = len(targets)
    u = bisect_log(lambda u: (W * grp_prev(u[:, None], eps, al)).sum(1) - targets, np.full(R, 1e-12), np.full(R, 1e12))
    X = (W * mos_w(u[:, None], eps, al)).sum(1)
    theta = u * (K * X + 1) / (K * X)
    return u, theta


def repro_a(theta, W, eps, K, al):
    return theta * K * (1 + al) * (W * eps ** 2).sum(1)


def equil_a(theta, W, eps, K, al):
    Rn = repro_a(theta, W, eps, K, al)

    def f(u):
        X = (W * mos_w(u[:, None], eps, al)).sum(1)
        return 1 - theta * K * X / (K * X + 1) / u

    u = bisect_log(f, np.full(len(theta), 1e-14), theta + 1)
    prev = (W * grp_prev(u[:, None], eps, al)).sum(1)
    return np.where(Rn > 1, prev, 0.0), Rn


def logit_fit(N: np.ndarray, P: np.ndarray) -> np.ndarray:
    """Logistic regression of proportions P (R, 4) with counts N (R, 4): region fixed effects + sprayed + roof.
    Returns (coef_sprayed, coef_roof). Newton-Raphson."""
    R = N.shape[0]
    rows, y, n = [], [], []
    for r in range(R):
        for i, (s, rf) in enumerate(GROUPS):
            if N[r, i] > 0:
                x = np.zeros(R + 2)
                x[r], x[R], x[R + 1] = 1, s, rf
                rows.append(x), y.append(P[r, i]), n.append(N[r, i])
    X, y, n = np.array(rows), np.array(y), np.array(n, float)
    keep = X[:, :R].sum(0) > 0
    X = np.column_stack([X[:, :R][:, keep], X[:, R:]])
    beta = np.zeros(X.shape[1])
    for _ in range(50):
        mu = 1 / (1 + np.exp(-X @ beta))
        grad = X.T @ (n * (y - mu))
        H = X.T @ (X * (n * mu * (1 - mu))[:, None])
        step = np.linalg.solve(H, grad)
        beta += step
        if np.max(np.abs(step)) < 1e-12:
            break
    return beta[-2:]


def calibrate_eps(target_log_or, targets, W, N, K, al):
    def resid(le):
        eps = eps_vector(*np.exp(le))
        u, _ = calibrate_a(targets, W, eps, K, al)
        return logit_fit(N, grp_prev(u[:, None], eps, al)) - target_log_or

    sol = root(resid, x0=np.asarray(target_log_or, float), method="hybr", options={"xtol": 1e-10})
    if not sol.success or np.max(np.abs(resid(sol.x))) > 1e-7:
        raise RuntimeError(f"exposure calibration failed: {sol.message}")
    return eps_vector(*np.exp(sol.x)), np.exp(sol.x)


def part_a(targets, W, N, K, al, target_log_or, scen):
    eps, e2 = calibrate_eps(target_log_or, targets, W, N, K, al)
    _, theta = calibrate_a(targets, W, eps, K, al)
    out = {"R0_no_levers": theta * K * (1 + al)}
    for k, ws in scen.items():
        out[f"prev_{k}"], out[f"Rc_{k}"] = equil_a(theta, ws, eps, K, al)
    return out, e2


# ---------------------------------------------------------------- part A dynamics

def bins(al: float, J: int = N_BINS) -> np.ndarray:
    """Conditional mean biting weight in J equal-probability bins of Gamma(mean 1, variance al)."""
    k = 1 / al
    q = gamma_dist.ppf(np.linspace(0, 1, J + 1), k, scale=1 / k)
    return J * np.diff(gamma_dist.cdf(q, k + 1, scale=1 / k))


def flow_matrix(w: np.ndarray, w_new: np.ndarray) -> np.ndarray:
    """T[i, j]: share of all children moving from group i to group j under raise_share."""
    s_old, s_new = w[2] + w[3], w_new[2] + w_new[3]
    r_old, r_new = w[1] + w[3], w_new[1] + w_new[3]
    f_s = (s_new - s_old) / (1 - s_old) if s_new > s_old + 1e-15 else 0.0
    f_r = (r_new - r_old) / (1 - r_old) if r_new > r_old + 1e-15 else 0.0
    T = np.zeros((4, 4))
    for i, (s, rf) in enumerate(GROUPS):
        for ns, ps in ([(1, 1.0)] if s else [(1, f_s), (0, 1 - f_s)]):
            for nr, pr in ([(1, 1.0)] if rf else [(1, f_r), (0, 1 - f_r)]):
                T[i, GROUPS.index((ns, nr))] += w[i] * ps * pr
    assert np.allclose(T.sum(0), w_new, atol=1e-12)
    return T


def simulate(target, w, w_new, eps, al, days, p=CENTRAL):
    s = bins(al)
    K = p["a"] * p["c"] / p["g"]
    P = np.exp(-p["g"] * p["v"])
    mean_prev = lambda u, ww: float(ww @ (1 - np.exp(-eps[:, None] * s[None, :] * u)).mean(1))
    u0 = brentq(lambda u: mean_prev(u, w) - target, 1e-12, 1e12, xtol=1e-15, rtol=1e-13)
    x0 = 1 - np.exp(-eps[:, None] * s[None, :] * u0)
    X0 = float(w @ (eps * (s[None, :] * x0).mean(1)))
    theta = u0 * (K * X0 + 1) / (K * X0)
    m = theta * p["r"] / (p["a"] * p["b"] * P)
    z0 = P * K * X0 / (K * X0 + 1)
    T = flow_matrix(w, w_new)
    x_start = np.where(w_new[:, None] > 0, (T.T @ x0) / np.where(w_new > 0, w_new, 1)[:, None], 0.0)

    def rhs(t, y):
        x = y[:-1].reshape(4, -1)
        z = y[-1]
        h = eps[:, None] * s[None, :] * m * p["a"] * p["b"] * z
        hr = h / p["r"]
        rho = np.where(hr > 1e-9, h / np.expm1(np.maximum(hr, 1e-300)), p["r"] * (1 - hr / 2))
        dx = h * (1 - x) - rho * x
        Xt = float(w_new @ (eps * (s[None, :] * x).mean(1)))
        dz = p["a"] * p["c"] * Xt * (P - z) - p["g"] * z
        return np.append(dx.ravel(), dz)

    t_eval = np.arange(0, days + 1, 5.0)
    sol = solve_ivp(rhs, (0, days), np.append(x_start.ravel(), z0), t_eval=t_eval, method="RK45",
                    rtol=1e-8, atol=1e-11)
    xs = sol.y[:-1].reshape(4, len(s), -1).mean(1)
    return pd.DataFrame({"day": sol.t, "children_infected": w_new @ xs, "mosquitoes_infectious": sol.y[-1]})


# ---------------------------------------------------------------- main

def main() -> None:
    alpha = alpha_from_abstract()
    log(f"alpha from '20% receive 80%' under gamma biting: {alpha:.4f} (shape {1 / alpha:.4f}); check top-20% share "
        f"{top_share(alpha):.6f}")

    d = pd.read_parquet(DATA)
    gt = group_table(d)
    pop = d.assign(w=d["hv005"] / 1e6).groupby("hv024")["w"].sum().rename("pop_weight")
    ci = pd.read_csv(TABLES / "sq2_regional_ci.csv")[["hv024", "pct", "ci_low", "ci_high"]]
    reg = gt.merge(ci, on="hv024", validate="one_to_one").merge(pop, left_on="hv024", right_index=True)
    reg = reg.sort_values("hv024").reset_index(drop=True)
    assert len(reg) == 15
    W = reg[[f"w{i}{r}" for i, r in GROUPS]].to_numpy()
    N = reg[[f"n{i}{r}" for i, r in GROUPS]].to_numpy()
    target = reg["pct"].to_numpy() / 100
    popw = (reg["pop_weight"] / reg["pop_weight"].sum()).to_numpy()
    coef = pd.read_csv(TABLES / "sq1_coefficients.csv").set_index("term")
    b_irs, se_irs = coef.loc["IRS: yes", ["coef", "se"]]
    b_roof, se_roof = coef.loc["Finished roof", ["coef", "se"]]
    target_log_or = np.array([b_irs, b_roof])
    levers = pd.read_csv(TABLES / "sq3_region_levers.csv")
    roof_target = float(levers.loc[levers["region"] == "All regions", "pct_finished_roof"].iloc[0]) / 100
    scen = scenario_weights(W, roof_target)
    K_c = CENTRAL["a"] * CENTRAL["c"] / CENTRAL["g"]
    log(f"adjusted OR: IRS {np.exp(b_irs):.4f}, roof {np.exp(b_roof):.4f}; roof target {roof_target:.4f}; "
        f"IRS target {IRS_TARGET}; children {int(N.sum()):,}")

    # ---------------- central
    cB = part_b(target, W, eps_vector(np.exp(b_irs), np.exp(b_roof)), scen)
    cA, e_c = part_a(target, W, N, K_c, alpha, target_log_or, scen)
    log(f"part A calibrated exposure factors (central): eps_IRS = {e_c[0]:.4f}, eps_roof = {e_c[1]:.4f}")
    pd.DataFrame({"alpha": [alpha], "eps_irs": [e_c[0]], "eps_roof": [e_c[1]],
                  "target_or_irs": [np.exp(b_irs)], "target_or_roof": [np.exp(b_roof)]}).to_csv(
        TABLES / "sq3_scen_eps.csv", index=False)

    # ---------------- draws
    rng = np.random.default_rng(SEED)
    q = tdist.ppf(0.975, DF_SQ2)
    lg = lambda p: np.log(p / (1 - p))
    se_logit = ((lg(reg["ci_high"] / 100) - lg(reg["ci_low"] / 100)) / (2 * q)).to_numpy()
    a = rng.uniform(*RANGE_A, N_DRAWS)
    g = rng.uniform(*RANGE_G, N_DRAWS)
    Kd = a * CENTRAL["c"] / g
    l_irs = rng.normal(b_irs, se_irs, N_DRAWS)
    l_roof = rng.normal(b_roof, se_roof, N_DRAWS)
    tgt = 1 / (1 + np.exp(-(lg(target) + rng.normal(size=(N_DRAWS, 15)) * se_logit)))
    dB = {k: np.empty((N_DRAWS, 15)) for k in SCENARIOS}
    dA = {k: np.empty((N_DRAWS, 15)) for k in cA}
    eps_draws = np.empty((N_DRAWS, 2))
    for n in range(N_DRAWS):
        rB = part_b(tgt[n], W, eps_vector(np.exp(l_irs[n]), np.exp(l_roof[n])), scen)
        for k in SCENARIOS:
            dB[k][n] = rB[k]
        rA, eps_draws[n] = part_a(tgt[n], W, N, Kd[n], alpha, np.array([l_irs[n], l_roof[n]]), scen)
        for k in rA:
            dA[k][n] = rA[k]
        if (n + 1) % 500 == 0:
            print(f"  draw {n + 1}/{N_DRAWS}")
    log(f"part A exposure factors across draws: eps_IRS {np.quantile(eps_draws[:, 0], [0.025, 0.5, 0.975]).round(4)}, "
        f"eps_roof {np.quantile(eps_draws[:, 1], [0.025, 0.5, 0.975]).round(4)}")

    # ---------------- results table
    rows = []
    for part, cen, dr in (("B_no_feedback", cB, dB), ("A_transmission", cA, dA)):
        for k_r, rname in enumerate(list(reg["region"]) + ["All regions"]):
            out = {"part": part, "region": rname}
            if rname == "All regions":
                out["observed_pct"] = float(popw @ reg["pct"].to_numpy())
                for sc in SCENARIOS:
                    v = 100 * dr[f"{sc}" if part.startswith("B") else f"prev_{sc}"] @ popw
                    c = 100 * float(popw @ cen[sc if part.startswith("B") else f"prev_{sc}"])
                    out[f"prev_{sc}"], (out[f"prev_{sc}_lo"], out[f"prev_{sc}_hi"]) = c, np.quantile(v, [0.025, 0.975])
                    if sc != "current":
                        base = 100 * dr["current" if part.startswith("B") else "prev_current"] @ popw
                        out[f"change_{sc}"] = c - out["prev_current"]
                        out[f"change_{sc}_lo"], out[f"change_{sc}_hi"] = np.quantile(v - base, [0.025, 0.975])
            else:
                out["observed_pct"] = reg.loc[k_r, "pct"]
                for key in cen:
                    name = key if key.startswith(("prev", "Rc", "R0")) else f"prev_{key}"
                    scale = 1 if name.startswith("R") else 100
                    out[name] = scale * cen[key][k_r]
                    out[f"{name}_lo"], out[f"{name}_hi"] = scale * np.quantile(dr[key][:, k_r], [0.025, 0.975])
                for sc in SCENARIOS[1:]:
                    kc, kb = (sc, "current") if part.startswith("B") else (f"prev_{sc}", "prev_current")
                    ch = 100 * (dr[kc][:, k_r] - dr[kb][:, k_r])
                    out[f"change_{sc}"] = 100 * (cen[kc][k_r] - cen[kb][k_r])
                    out[f"change_{sc}_lo"], out[f"change_{sc}_hi"] = np.quantile(ch, [0.025, 0.975])
            rows.append(out)
    res = pd.DataFrame(rows)
    res.to_csv(TABLES / "sq3_scen_results.csv", index=False)

    # ---------------- sensitivity to alpha (central parameters)
    srows = []
    for al in SENSITIVITY_ALPHAS + [alpha]:
        rA, e2 = part_a(target, W, N, K_c, al, target_log_or, scen)
        for k_r, rname in enumerate(reg["region"]):
            srows.append({"alpha": al, "region": rname, "eps_irs": e2[0], "eps_roof": e2[1],
                          **{k: (100 * v[k_r] if k.startswith("prev") else v[k_r]) for k, v in rA.items()}})
        srows.append({"alpha": al, "region": "All regions", "eps_irs": e2[0], "eps_roof": e2[1],
                      **{f"prev_{sc}": 100 * float(popw @ rA[f"prev_{sc}"]) for sc in SCENARIOS}})
    pd.DataFrame(srows).to_csv(TABLES / "sq3_scen_sensitivity.csv", index=False)

    # ---------------- checks
    log("\nChecks")
    log(f"  part B: max |current - observed| = {np.max(np.abs(cB['current'] - target)) * 100:.2e} points")
    log(f"  part A: max |current - observed| = {np.max(np.abs(cA['prev_current'] - target)) * 100:.2e} points")
    eps_c = eps_vector(*e_c)
    u, _ = calibrate_a(target, W, eps_c, K_c, alpha)
    log(f"  part A: model log ORs from the regression = {logit_fit(N, grp_prev(u[:, None], eps_c, alpha)).round(6)} "
        f"vs targets {target_log_or.round(6)}")
    # R by linearisation vs numerical threshold: scale theta so that R = 1 +/- 1e-3 and check prevalence
    k8 = int(reg.index[reg["region"] == "Karamoja"][0])
    _, th = calibrate_a(target[[k8]], W[[k8]], eps_c, K_c, alpha)
    R8 = repro_a(th, W[[k8]], eps_c, K_c, alpha)[0]
    for f_ in (0.999, 1.001):
        pv, _ = equil_a(th / R8 * f_, W[[k8]], eps_c, K_c, alpha)
        log(f"  threshold check (Karamoja, R scaled to {f_}): equilibrium prevalence {100 * pv[0]:.5f}%")
    # discretised dynamics reach the analytic equilibrium
    for sc in ("current", "combined"):
        sim = simulate(target[k8], W[k8], scen[sc][k8], eps_c, alpha, 30 * 365)
        log(f"  Karamoja {sc}: simulated after 30 years {100 * sim['children_infected'].iloc[-1]:.3f}% vs "
            f"analytic {100 * cA[f'prev_{sc}'][k8]:.3f}% ({N_BINS} bins)")

    # ---------------- curves
    by_prev = reg.sort_values("pct").reset_index(drop=True)
    chosen = [by_prev.iloc[-1]["region"], reg.assign(sp=W[:, 2] + W[:, 3]).sort_values("sp").iloc[-1]["region"],
              by_prev.iloc[len(by_prev) // 2]["region"]]
    log(f"\nCurve regions (highest prevalence, highest spraying, median prevalence): {chosen}")
    crows = []
    for rname in chosen:
        k = int(reg.index[reg["region"] == rname][0])
        for sc in SCENARIOS:
            crows.append(simulate(target[k], W[k], scen[sc][k], eps_c, alpha, CURVE_DAYS).assign(region=rname,
                                                                                                  scenario=sc))
    pd.concat(crows).to_csv(TABLES / "sq3_scen_curves.csv", index=False)

    # ---------------- summary
    pd.set_option("display.width", 250)
    for part in ("B_no_feedback", "A_transmission"):
        t = res[res["part"] == part]
        cols = ["region", "observed_pct"] + [f"prev_{s}" for s in SCENARIOS[1:]]
        if part.startswith("A"):
            cols += ["Rc_current", "Rc_irs90", "Rc_combined", "R0_no_levers"]
        log(f"\n[{part}] central\n" + t[cols].round(2).to_string(index=False))
        log(f"[{part}] ranges, combined\n" + t[["region", "prev_combined_lo", "prev_combined_hi",
                                               "change_combined", "change_combined_lo",
                                               "change_combined_hi"]].round(2).to_string(index=False))
    (TABLES / "sq3_scen_log.txt").write_text("\n".join(LOG), encoding="utf-8")


if __name__ == "__main__":
    main()
