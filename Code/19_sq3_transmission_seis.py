"""Step 4, sub-question 3: host-vector compartmental model (children S -> E -> I -> S, mosquitoes S -> E -> I),
one per region, calibrated to the regional prevalence; spraying and roofs as levers. Agreed with the user 2026-12-13.

Run with:  cd Code && uv run python 19_sq3_transmission_seis.py
           (after 12_sq1_logistic.py, 14_sq2_regional_ci.py and 15_fig7_sq3_levers_by_region.py; uses helpers from
            18_sq3_scenarios.py)

Reads   outputs/data/analysis.parquet, outputs/tables/sq1_coefficients.csv, sq2_regional_ci.csv, sq3_region_levers.csv
Writes  outputs/tables/sq3_seis_results.csv     per region: R0 (no levers), Rc now and under each scenario, lever factor,
                                                equilibrium prevalence under each scenario; central and 2.5-97.5% range
        outputs/tables/sq3_seis_threshold.csv   coverage at which Rc = 1, per region, at the calibrated R0 and at the
                                                published entomological R0 values (Smith et al. 2007)
        outputs/tables/sq3_seis_timing.csv      time for prevalence to halve and to fall below 1%, per region/scenario
        outputs/tables/sq3_seis_curves.csv      compartments over time, every region and scenario, central parameters
        outputs/tables/sq3_seis_log.txt         checks and summary

Children, group i (sprayed x finished roof, weight w_i), biting weight s ~ Gamma(mean 1, variance alpha):
    dS/dt = -lam S + rho(lam) I          lam = eps_i s m a b I_v              (force of infection)
    dE/dt =  lam S - sig_h E             sig_h = 1 / prepatent period (Roestenberg et al. 2012)
    I = 1 - S - E                         rho(lam) = lam / (exp(lam / r) - 1)  (Macdonald-Dietz recovery; -> r as lam -> 0)
Mosquitoes (births = deaths, g):
    dE_v/dt = a c X S_v - (sig_v + g) E_v      X = sum_i w_i eps_i E_s[s I_i(s)]   (bites on infected children)
    dI_v/dt = sig_v E_v - g I_v                S_v = 1 - E_v - I_v,  sig_v = 1 / v
Equilibrium, y = lam / r = eps s u with u = m a b I_v / r:
    I(s) = (1 - e^-y) / (1 + (r / sig_h) y e^-y)
    u = theta K X / (K X + 1),  theta = m a b P / r,  P = sig_v / (sig_v + g),  K = a c / g
    R = theta K (1 + alpha) sum_i w_i eps_i^2        (Smith et al. 2012, Box 8 form, x (1 + alpha): Smith et al. 2007)
The gamma expectation uses generalised Gauss-Laguerre quadrature (N_NODES nodes), for equilibria and dynamics alike.
eps_IRS, eps_roof are calibrated so that a region-fixed-effects logistic regression of the model's expected positives
(sub-question 1 counts per region and group) returns the adjusted odds ratios.

Seed 20261213; 2,000 draws for equilibria and reproduction numbers, the first N_TIMING_DRAWS of them for the timings (simulated over TIMING_YEARS).
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp
from scipy.optimize import root
from scipy.special import gamma as gamma_fn, roots_genlaguerre
from scipy.stats import t as tdist

sys.stdout.reconfigure(encoding="utf-8")
CODE = Path(__file__).resolve().parent
sys.path.insert(0, str(CODE))
h18 = importlib.import_module("18_sq3_scenarios")      # tested helpers: groups, scenarios, root finding, regression
GROUPS, SCENARIOS = h18.GROUPS, h18.SCENARIOS
TABLES = CODE / "outputs" / "tables"
DATA = CODE / "outputs" / "data" / "analysis.parquet"

SEED = 20261213
N_DRAWS = 2000
N_TIMING_DRAWS = 100
TIMING_YEARS = 5           # horizon for the timing draws; a region not curbed by then is recorded as such
N_NODES = 40
YEARS = 15
IRS_TARGET = 0.90
CENTRAL = dict(a=0.3, b=0.5, c=0.5, g=0.1, v=10.0, r=0.01, prepatent=10.0)
RANGES = dict(a=(0.01, 0.5), g=(0.05, 0.5),                 # Mandal et al. (2011)
              v=(5.0, 15.0),                                 # Mandal et al. (2011)
              r=(1 / 220, 1 / 55),                           # Bretscher et al. (2011): mean duration 55-220 days
              prepatent=(7.0, 14.5))                         # Roestenberg et al. (2012)
LIT_R0 = {"lit_q25": 30.0, "lit_median": 115.0, "lit_q75": 815.0}   # Smith et al. (2007), 121 African populations
DF_SQ2 = 324

LOG: list[str] = []


def log(*parts) -> None:
    line = " ".join(str(p) for p in parts)
    print(line)
    LOG.append(line)


# ---------------------------------------------------------------- quadrature over biting weights

def nodes(alpha: float, n: int = N_NODES):
    k = 1 / alpha
    x, w = roots_genlaguerre(n, k - 1)
    return x / k, w / gamma_fn(k)          # biting weights s_j and probabilities q_j


# ---------------------------------------------------------------- equilibrium

def infected(y, rr):
    """Equilibrium share infected (detectable) at y = lam / r, rr = r / sig_h."""
    e = np.exp(-y)
    return (1 - e) / (1 + rr * y * e)


class Model:
    def __init__(self, alpha, rr, K):
        self.s, self.q = nodes(alpha)
        self.alpha, self.rr, self.K = alpha, rr, K

    def grp(self, u, eps):                       # u (R,), eps (4,) -> group prevalence (R, 4)
        y = eps[None, :, None] * self.s[None, None, :] * u[:, None, None]
        return (infected(y, self.rr) * self.q).sum(-1)

    def X(self, u, eps, W):
        y = eps[None, :, None] * self.s[None, None, :] * u[:, None, None]
        return (W * eps * (infected(y, self.rr) * self.s * self.q).sum(-1)).sum(1)

    def calibrate(self, target, W, eps):
        R = len(target)
        u = h18.bisect_log(lambda u: (W * self.grp(u, eps)).sum(1) - target, np.full(R, 1e-12), np.full(R, 1e12))
        X = self.X(u, eps, W)
        return u, u * (self.K * X + 1) / (self.K * X)

    def repro(self, theta, W, eps):
        return theta * self.K * (1 + self.alpha) * (W * eps ** 2).sum(1)

    def equilibrium(self, theta, W, eps):
        Rn = self.repro(theta, W, eps)

        def f(u):
            X = self.X(u, eps, W)
            return 1 - theta * self.K * X / (self.K * X + 1) / u

        u = h18.bisect_log(f, np.full(len(theta), 1e-14), theta + 1)
        prev = (W * self.grp(u, eps)).sum(1)
        return np.where(Rn > 1, prev, 0.0), np.where(Rn > 1, u, 0.0), Rn


def calibrate_eps(model, target_log_or, target, W, N):
    def resid(le):
        eps = h18.eps_vector(*np.exp(le))
        u, _ = model.calibrate(target, W, eps)
        return h18.logit_fit(N, model.grp(u, eps)) - target_log_or

    sol = root(resid, x0=np.asarray(target_log_or, float), method="hybr", options={"xtol": 1e-10})
    if not sol.success or np.max(np.abs(resid(sol.x))) > 1e-7:
        raise RuntimeError(f"exposure calibration failed: {sol.message}")
    return h18.eps_vector(*np.exp(sol.x)), np.exp(sol.x)


def run(model, target, W, N, target_log_or, scen):
    eps, e2 = calibrate_eps(model, target_log_or, target, W, N)
    u0, theta = model.calibrate(target, W, eps)
    out = {"R0_no_levers": model.repro(theta, np.ones_like(W) * np.array([1, 0, 0, 0]), eps)}
    for k, ws in scen.items():
        out[f"prev_{k}"], _, out[f"Rc_{k}"] = model.equilibrium(theta, ws, eps)
    return out, e2, eps, theta


# ---------------------------------------------------------------- coverage thresholds

def coverage_needed(w: np.ndarray, eps: np.ndarray, R0: float, lever: int, other=None) -> float:
    """Coverage of one lever (0 spraying, 1 roof) at which Rc = 1, moving children at random from the current mix,
    with the other lever as it is (or first raised to `other`). nan if Rc is already <= 1; inf if not reachable."""
    if other is not None:
        w = h18.raise_share(w, 1 - lever, other)[0]
    rc = lambda cov: R0 * float(h18.raise_share(w, lever, cov)[0] @ eps ** 2)
    on = sum(w[i] for i, g in enumerate(GROUPS) if g[lever] == 1)
    if rc(on) <= 1:
        return np.nan
    if rc(1.0) > 1:
        return np.inf
    lo, hi = on, 1.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if rc(mid) > 1 else (lo, mid)
    return (lo + hi) / 2


# ---------------------------------------------------------------- dynamics

def simulate(target, w, w_new, eps, p, alpha, years=YEARS, step=5.0):
    """Compartments over time from the calibrated equilibrium, with w_new switched on at t = 0."""
    K, sig_h, sig_v = p["a"] * p["c"] / p["g"], 1 / p["prepatent"], 1 / p["v"]
    P = sig_v / (sig_v + p["g"])
    m_ = Model(alpha, p["r"] / sig_h, K)
    s, q = m_.s, m_.q
    u0, theta = m_.calibrate(np.array([target]), w[None, :], eps)
    u0, theta = u0[0], theta[0]
    m = theta * p["r"] / (p["a"] * p["b"] * P)
    y = eps[:, None] * s[None, :] * u0
    I0 = infected(y, m_.rr)
    S0 = np.exp(-y) / (1 + m_.rr * y * np.exp(-y))
    E0 = 1 - S0 - I0
    X0 = float(w @ (eps * (I0 * s * q).sum(1)))
    Iv0 = P * K * X0 / (K * X0 + 1)
    Ev0 = Iv0 * p["g"] / sig_v
    T = h18.flow_matrix(w, w_new)
    den = np.where(w_new > 0, w_new, 1)[:, None]
    mix = lambda A: np.where(w_new[:, None] > 0, (T.T @ A) / den, A)
    y0 = np.concatenate([mix(S0).ravel(), mix(E0).ravel(), [Ev0, Iv0]])
    n = 4 * len(s)

    def rhs(t, yv):
        S, E = yv[:n].reshape(4, -1), yv[n:2 * n].reshape(4, -1)
        Ev, Iv = yv[-2], yv[-1]
        I = 1 - S - E
        lam = eps[:, None] * s[None, :] * m * p["a"] * p["b"] * Iv
        lr = lam / p["r"]
        rho = np.where(lr > 1e-8, lam / np.expm1(np.minimum(lr, 700)), p["r"] * (1 - lr / 2))
        dS = -lam * S + rho * I
        dE = lam * S - sig_h * E
        X = float(w_new @ (eps * (I * s * q).sum(1)))
        dEv = p["a"] * p["c"] * X * (1 - Ev - Iv) - (sig_v + p["g"]) * Ev
        dIv = sig_v * Ev - p["g"] * Iv
        return np.concatenate([dS.ravel(), dE.ravel(), [dEv, dIv]])

    days = years * 365
    sol = solve_ivp(rhs, (0, days), y0, t_eval=np.arange(0, days + 1, step), method="LSODA", rtol=1e-8, atol=1e-11)
    S = sol.y[:n].reshape(4, len(s), -1)
    E = sol.y[n:2 * n].reshape(4, len(s), -1)
    I = 1 - S - E
    avg = lambda A: w_new @ (A * q[None, :, None]).sum(1)
    return pd.DataFrame({"day": sol.t, "children_S": avg(S), "children_E": avg(E), "children_I": avg(I),
                         "mosq_S": 1 - sol.y[-2] - sol.y[-1], "mosq_E": sol.y[-2], "mosq_I": sol.y[-1]})


def timings(curve: pd.DataFrame, prev0: float) -> dict:
    x, d = curve["children_I"].to_numpy(), curve["day"].to_numpy()
    half = d[np.argmax(x <= 0.5 * prev0)] if (x <= 0.5 * prev0).any() else np.nan
    if prev0 <= 0.01:
        below = 0.0
    else:
        below = d[np.argmax(x <= 0.01)] if (x <= 0.01).any() else np.nan
    return {"days_to_half": half, "days_below_1pct": below, "prev_end": x[-1]}


# ---------------------------------------------------------------- main

def main() -> None:
    alpha = h18.alpha_from_abstract()
    d = pd.read_parquet(DATA)
    gt = h18.group_table(d)
    pop = d.assign(w=d["hv005"] / 1e6).groupby("hv024")["w"].sum().rename("pop_weight")
    ci = pd.read_csv(TABLES / "sq2_regional_ci.csv")[["hv024", "pct", "ci_low", "ci_high"]]
    reg = gt.merge(ci, on="hv024", validate="one_to_one").merge(pop, left_on="hv024", right_index=True)
    reg = reg.sort_values("hv024").reset_index(drop=True)
    W = reg[[f"w{i}{r}" for i, r in GROUPS]].to_numpy()
    N = reg[[f"n{i}{r}" for i, r in GROUPS]].to_numpy()
    target = reg["pct"].to_numpy() / 100
    names = list(reg["region"])
    popw = (reg["pop_weight"] / reg["pop_weight"].sum()).to_numpy()
    coef = pd.read_csv(TABLES / "sq1_coefficients.csv").set_index("term")
    b_irs, se_irs = coef.loc["IRS: yes", ["coef", "se"]]
    b_roof, se_roof = coef.loc["Finished roof", ["coef", "se"]]
    tlo = np.array([b_irs, b_roof])
    lev = pd.read_csv(TABLES / "sq3_region_levers.csv")
    roof_target = float(lev.loc[lev["region"] == "All regions", "pct_finished_roof"].iloc[0]) / 100
    scen = h18.scenario_weights(W, roof_target)
    p = CENTRAL
    s_, q_ = nodes(alpha)
    log(f"alpha {alpha:.4f}; quadrature {N_NODES} nodes: sum q = {q_.sum():.8f}, E[s] = {q_ @ s_:.8f}, "
        f"E[s^2] = {q_ @ s_ ** 2:.6f} (expected {1 + alpha:.6f})")

    # ---------------- central
    model_c = Model(alpha, p["r"] * p["prepatent"], p["a"] * p["c"] / p["g"])
    cen, e_c, eps_c, theta_c = run(model_c, target, W, N, tlo, scen)
    log(f"central exposure factors: eps_IRS = {e_c[0]:.4f}, eps_roof = {e_c[1]:.4f}; "
        f"lever factor Rc/R0 = (1 - {1 - e_c[0] ** 2:.4f} S)(1 - {1 - e_c[1] ** 2:.4f} F) for independent coverage")

    # ---------------- draws
    rng = np.random.default_rng(SEED)
    q = tdist.ppf(0.975, DF_SQ2)
    lg = lambda x: np.log(x / (1 - x))
    se_logit = ((lg(reg["ci_high"] / 100) - lg(reg["ci_low"] / 100)) / (2 * q)).to_numpy()
    dr = {k: rng.uniform(*RANGES[k], N_DRAWS) for k in ("a", "g", "v", "r", "prepatent")}
    l_irs, l_roof = rng.normal(b_irs, se_irs, N_DRAWS), rng.normal(b_roof, se_roof, N_DRAWS)
    tgt = 1 / (1 + np.exp(-(lg(target) + rng.normal(size=(N_DRAWS, 15)) * se_logit)))
    D = {k: np.empty((N_DRAWS, 15)) for k in cen}
    D["factor_combined"] = np.empty((N_DRAWS, 15))
    eps_draws = np.empty((N_DRAWS, 4))
    for n in range(N_DRAWS):
        mod = Model(alpha, dr["r"][n] * dr["prepatent"][n], dr["a"][n] * CENTRAL["c"] / dr["g"][n])
        o, _, eps_draws[n], _ = run(mod, tgt[n], W, N, np.array([l_irs[n], l_roof[n]]), scen)
        for k in o:
            D[k][n] = o[k]
        D["factor_combined"][n] = o["Rc_combined"] / o["Rc_current"]
        if (n + 1) % 500 == 0:
            print(f"  draw {n + 1}/{N_DRAWS}")

    rows = []
    for k_r, rn in enumerate(names):
        out = {"region": rn, "observed_pct": 100 * target[k_r]}
        for key in cen:
            sc = 100 if key.startswith("prev") else 1
            out[key] = sc * cen[key][k_r]
            out[f"{key}_lo"], out[f"{key}_hi"] = sc * np.quantile(D[key][:, k_r], [0.025, 0.975])
        out["factor_combined"] = cen["Rc_combined"][k_r] / cen["Rc_current"][k_r]
        out["factor_combined_lo"], out["factor_combined_hi"] = np.quantile(D["factor_combined"][:, k_r], [0.025, 0.975])
        rows.append(out)
    nat = {"region": "All regions", "observed_pct": 100 * float(popw @ target)}
    for sc_ in SCENARIOS:
        nat[f"prev_{sc_}"] = 100 * float(popw @ cen[f"prev_{sc_}"])
        nat[f"prev_{sc_}_lo"], nat[f"prev_{sc_}_hi"] = 100 * np.quantile(D[f"prev_{sc_}"] @ popw, [0.025, 0.975])
    rows.append(nat)
    res = pd.DataFrame(rows)
    res.to_csv(TABLES / "sq3_seis_results.csv", index=False)

    # ---------------- coverage thresholds
    trows = []
    for k_r, rn in enumerate(names):
        w = W[k_r]
        R0_reg = cen["R0_no_levers"][k_r]
        for label, R0 in [("calibrated", R0_reg)] + list(LIT_R0.items()):
            trows.append({"region": rn, "R0_basis": label, "R0": R0,
                          "Rc_now": R0 * float(w @ eps_c ** 2),
                          "spray_needed_roofs_as_now": coverage_needed(w, eps_c, R0, 0),
                          "roof_needed_spraying_as_now": coverage_needed(w, eps_c, R0, 1),
                          "spray_needed_roofs_national": coverage_needed(w, eps_c, R0, 0, roof_target),
                          "Rc_full_coverage_both": R0 * eps_c[3] ** 2})
    thr = pd.DataFrame(trows)
    thr.to_csv(TABLES / "sq3_seis_threshold.csv", index=False)

    # ---------------- curves (central) and timings
    crows, trows2 = [], []
    for k_r, rn in enumerate(names):
        for sc_ in SCENARIOS:
            cur = simulate(target[k_r], W[k_r], scen[sc_][k_r], eps_c, p, alpha)
            crows.append(cur.assign(region=rn, scenario=sc_))
            if sc_ != "current":
                trows2.append({"region": rn, "scenario": sc_, "draw": "central", **timings(cur, target[k_r])})
    curves = pd.concat(crows)
    curves.to_csv(TABLES / "sq3_seis_curves.csv", index=False)
    log(f"\ntiming draws: {N_TIMING_DRAWS} (combined scenario)")
    for n in range(N_TIMING_DRAWS):
        pn = dict(CENTRAL, **{k: dr[k][n] for k in ("a", "g", "v", "r", "prepatent")})
        epsn = eps_draws[n]
        for k_r, rn in enumerate(names):
            cur = simulate(tgt[n, k_r], W[k_r], h18.scenario_weights(W[[k_r]], roof_target)["combined"][0], epsn, pn,
                           alpha, years=TIMING_YEARS, step=5.0)
            trows2.append({"region": rn, "scenario": "combined", "draw": n, **timings(cur, tgt[n, k_r])})
        if (n + 1) % 50 == 0:
            print(f"  timing draw {n + 1}/{N_TIMING_DRAWS}")
    tim = pd.DataFrame(trows2)
    tim.to_csv(TABLES / "sq3_seis_timing.csv", index=False)

    # ---------------- checks
    log("\nChecks")
    log(f"  max |model current prevalence - observed| = {np.max(np.abs(cen['prev_current'] - target)) * 100:.2e} points")
    u, _ = model_c.calibrate(target, W, eps_c)
    log(f"  regression on model expected positives: {h18.logit_fit(N, model_c.grp(u, eps_c)).round(6)} vs {tlo.round(6)}")
    for rn in names:
        c0 = curves[(curves.region == rn) & (curves.scenario == "current")]["children_I"]
        k_r = names.index(rn)
        if abs(c0.iloc[-1] - target[k_r]) > 1e-5 or abs(c0.max() - c0.min()) > 1e-5:
            log(f"  WARNING {rn}: baseline drifts ({c0.min():.6f}-{c0.max():.6f} vs {target[k_r]:.6f})")
    log("  baseline curves stay at the observed prevalence in every region (else a warning is printed above)")
    k8 = names.index("Karamoja")
    for sc_ in ("irs90", "roof_national"):
        end = simulate(target[k8], W[k8], scen[sc_][k8], eps_c, p, alpha, years=60, step=30)["children_I"].iloc[-1]
        log(f"  Karamoja {sc_}: simulated after 60 years {100 * end:.4f}% vs equilibrium {100 * cen[f'prev_{sc_}'][k8]:.4f}%")
    # quadrature accuracy: 40 vs 120 nodes at central values
    m120 = Model(alpha, model_c.rr, model_c.K)
    m120.s, m120.q = nodes(alpha, 120)
    _, th120 = m120.calibrate(target, W, eps_c)
    log(f"  quadrature: max relative difference in R0 (no levers), 40 vs 120 nodes: "
        f"{np.max(np.abs(model_c.calibrate(target, W, eps_c)[1] / th120 - 1)):.2e}")

    # ---------------- summary
    pd.set_option("display.width", 250)
    log("\n" + res[["region", "observed_pct", "R0_no_levers", "Rc_current", "Rc_current_lo", "Rc_current_hi",
                    "Rc_irs90", "Rc_roof_national", "Rc_combined", "factor_combined", "prev_irs90",
                    "prev_roof_national", "prev_combined"]].round(3).to_string(index=False))
    log("\n" + thr.round(3).to_string(index=False))
    tc = tim[tim.draw == "central"].pivot(index="region", columns="scenario", values=["days_to_half", "days_below_1pct"])
    log("\n" + tc.round(0).to_string())
    td = tim[(tim.draw != "central")].groupby("region")[["days_to_half", "days_below_1pct"]].quantile([0.025, 0.975])
    log("\n" + td.unstack().round(0).to_string())
    (TABLES / "sq3_seis_log.txt").write_text("\n".join(LOG), encoding="utf-8")


if __name__ == "__main__":
    main()
