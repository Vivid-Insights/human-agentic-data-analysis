"""Step 4, sub-question 3: what if spraying stopped? A check of the compartmental model against an observed resurgence.

Run with:  cd Code && uv run python 24_sq3_stop_spraying.py   (after 19_sq3_transmission_seis.py; uses its model)

Reads   outputs/data/analysis.parquet, outputs/tables/sq1_coefficients.csv, sq2_regional_ci.csv, sq3_region_levers.csv
Writes  outputs/tables/sq3_stop_results.csv   per region: incidence ratio months 10-31 vs start, prevalence after
                                              10 and 31 months, Rc before and after; central and range of 100 draws
        outputs/tables/sq3_stop_curves.csv    monthly new infections and prevalence, central parameters
        outputs/tables/sq3_stop_log.txt

Namuganga et al. (2021, Nature Communications 12:2635): after IRS stopped in 2014 in Kole, Kwania and Oyam (all in
Lango), laboratory-confirmed malaria cases at three outpatient clinics, all ages, were 5.24 times (95% CI 3.67-7.50)
the year before the final round, over months 10-31 after it. The comparable model quantity is the rate of new
infections in children (force of infection x uninfected children): the ratio of its mean over months 10-31 after
spraying stops to its value at the calibrated start. Spraying is removed at month 0; the paper's residual insecticide
effect (cases still falling for 4-5 months) is not modelled. Bukedi and Teso are run the same way, with no observation
to compare against.
Same calibration, parameters and draws as 19_sq3_transmission_seis.py (seed 20261213; first 100 draws).
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp
from scipy.stats import t as tdist

sys.stdout.reconfigure(encoding="utf-8")
CODE = Path(__file__).resolve().parent
sys.path.insert(0, str(CODE))
m19 = importlib.import_module("19_sq3_transmission_seis")
h18 = m19.h18
TABLES = CODE / "outputs" / "tables"
REGIONS = ["Lango", "Bukedi", "Teso"]
OBSERVED = {"region": "Lango", "irr": 5.24, "lo": 3.67, "hi": 7.50, "months": (10, 31)}
N_DRAWS = 100
MONTH = 365.25 / 12
LOG: list[str] = []


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.append(s)


def stop_weights(w: np.ndarray) -> np.ndarray:
    """All sprayed children become unsprayed, keeping their roof."""
    return np.array([w[0] + w[2], w[1] + w[3], 0.0, 0.0])


def simulate_stop(target, w, eps, p, alpha, months=31):
    """From the calibrated equilibrium with spraying as observed, remove spraying at t = 0. Returns monthly new
    infections per child per day (lambda * S, averaged over children) and prevalence."""
    K, sig_h, sig_v = p["a"] * p["c"] / p["g"], 1 / p["prepatent"], 1 / p["v"]
    P = sig_v / (sig_v + p["g"])
    mod = m19.Model(alpha, p["r"] / sig_h, K)
    s, q = mod.s, mod.q
    u0, theta = mod.calibrate(np.array([target]), w[None, :], eps)
    u0, theta = u0[0], theta[0]
    m = theta * p["r"] / (p["a"] * p["b"] * P)
    y = eps[:, None] * s[None, :] * u0
    I0 = m19.infected(y, mod.rr)
    S0 = np.exp(-y) / (1 + mod.rr * y * np.exp(-y))
    E0 = 1 - S0 - I0
    X0 = float(w @ (eps * (I0 * s * q).sum(1)))
    Iv0 = P * K * X0 / (K * X0 + 1)
    Ev0 = Iv0 * p["g"] / sig_v
    w_new = stop_weights(w)
    # children keep their infection status when their group changes: mix (0,r) with (1,r)
    def mix(A):
        out = A.copy()
        for r_, (i0, i1) in enumerate(((0, 2), (1, 3))):
            tot = w[i0] + w[i1]
            out[i0] = (w[i0] * A[i0] + w[i1] * A[i1]) / tot if tot > 0 else A[i0]
        return out
    S_, E_ = mix(S0), mix(E0)
    n = 4 * len(s)

    def lam_of(Iv):
        return eps[:, None] * s[None, :] * m * p["a"] * p["b"] * Iv

    def rhs(t, yv):
        S, E = yv[:n].reshape(4, -1), yv[n:2 * n].reshape(4, -1)
        Ev, Iv = yv[-2], yv[-1]
        I = 1 - S - E
        lam = lam_of(Iv)
        lr = lam / p["r"]
        rho = np.where(lr > 1e-8, lam / np.expm1(np.minimum(lr, 700)), p["r"] * (1 - lr / 2))
        X = float(w_new @ (eps * (I * s * q).sum(1)))
        return np.concatenate([(-lam * S + rho * I).ravel(), (lam * S - sig_h * E).ravel(),
                               [p["a"] * p["c"] * X * (1 - Ev - Iv) - (sig_v + p["g"]) * Ev, sig_v * Ev - p["g"] * Iv]])

    t_eval = np.arange(0, months * MONTH + 1e-9, MONTH / 4)
    sol = solve_ivp(rhs, (0, months * MONTH), np.concatenate([S_.ravel(), E_.ravel(), [Ev0, Iv0]]), t_eval=t_eval,
                    method="LSODA", rtol=1e-8, atol=1e-11)
    S = sol.y[:n].reshape(4, len(s), -1)
    E = sol.y[n:2 * n].reshape(4, len(s), -1)
    Iv = sol.y[-1]
    lam = eps[:, None, None] * s[None, :, None] * m * p["a"] * p["b"] * Iv[None, None, :]
    inc = w_new @ ((lam * S) * q[None, :, None]).sum(1)                  # new infections per child per day
    prev = w_new @ ((1 - S - E) * q[None, :, None]).sum(1)
    inc0 = float(w @ ((lam_of(Iv0) * S0) * q).sum(1))                     # at the start, before spraying stops
    Rc_before = mod.repro(np.array([theta]), w[None, :], eps)[0]
    Rc_after = mod.repro(np.array([theta]), w_new[None, :], eps)[0]
    return pd.DataFrame({"month": sol.t / MONTH, "incidence": inc, "prevalence": prev}), inc0, Rc_before, Rc_after


def summarise(cur, inc0, prev0, rb, ra):
    win = cur[(cur.month >= OBSERVED["months"][0]) & (cur.month <= OBSERVED["months"][1])]
    near = lambda mo: float(cur.loc[(cur.month - mo).abs().idxmin(), "prevalence"])
    return {"incidence_ratio_m10_31": float(win["incidence"].mean() / inc0), "prev_start": prev0,
            "prev_m10": near(10), "prev_m31": near(31), "Rc_before": rb, "Rc_after": ra}


def main():
    alpha = h18.alpha_from_abstract()
    d = pd.read_parquet(m19.DATA)
    gt = h18.group_table(d)
    ci = pd.read_csv(TABLES / "sq2_regional_ci.csv")[["hv024", "pct", "ci_low", "ci_high"]]
    reg = gt.merge(ci, on="hv024").sort_values("hv024").reset_index(drop=True)
    W = reg[[f"w{i}{r}" for i, r in h18.GROUPS]].to_numpy()
    N = reg[[f"n{i}{r}" for i, r in h18.GROUPS]].to_numpy()
    target = reg["pct"].to_numpy() / 100
    names = list(reg["region"])
    coef = pd.read_csv(TABLES / "sq1_coefficients.csv").set_index("term")
    b_irs, se_irs = coef.loc["IRS: yes", ["coef", "se"]]
    b_roof, se_roof = coef.loc["Finished roof", ["coef", "se"]]
    p = m19.CENTRAL
    model_c = m19.Model(alpha, p["r"] * p["prepatent"], p["a"] * p["c"] / p["g"])
    eps_c, _ = m19.calibrate_eps(model_c, np.array([b_irs, b_roof]), target, W, N)

    # same draws as 19_sq3_transmission_seis.py (same seed, same order of generation)
    rng = np.random.default_rng(m19.SEED)
    q = tdist.ppf(0.975, m19.DF_SQ2)
    lg = lambda x: np.log(x / (1 - x))
    se_logit = ((lg(reg["ci_high"] / 100) - lg(reg["ci_low"] / 100)) / (2 * q)).to_numpy()
    dr = {k: rng.uniform(*m19.RANGES[k], m19.N_DRAWS) for k in ("a", "g", "v", "r", "prepatent")}
    l_irs, l_roof = rng.normal(b_irs, se_irs, m19.N_DRAWS), rng.normal(b_roof, se_roof, m19.N_DRAWS)
    tgt = 1 / (1 + np.exp(-(lg(target) + rng.normal(size=(m19.N_DRAWS, 15)) * se_logit)))

    rows, curves = [], []
    for rn in REGIONS:
        k = names.index(rn)
        cur, inc0, rb, ra = simulate_stop(target[k], W[k], eps_c, p, alpha)
        cen = summarise(cur, inc0, target[k], rb, ra)
        curves.append(cur.assign(region=rn))
        draws = []
        for n in range(N_DRAWS):
            pn = dict(m19.CENTRAL, **{kk: dr[kk][n] for kk in ("a", "g", "v", "r", "prepatent")})
            mod_n = m19.Model(alpha, pn["r"] * pn["prepatent"], pn["a"] * pn["c"] / pn["g"])
            eps_n, _ = m19.calibrate_eps(mod_n, np.array([l_irs[n], l_roof[n]]), tgt[n], W, N)
            c_n, i_n, rb_n, ra_n = simulate_stop(tgt[n, k], W[k], eps_n, pn, alpha)
            draws.append(summarise(c_n, i_n, tgt[n, k], rb_n, ra_n))
        dd = pd.DataFrame(draws)
        row = {"region": rn, "sprayed_share_now": W[k][2] + W[k][3]}
        for key, v in cen.items():
            row[key] = v
            row[f"{key}_lo"], row[f"{key}_hi"] = np.quantile(dd[key], [0.025, 0.975])
        rows.append(row)
        log(f"{rn}: sprayed now {100 * row['sprayed_share_now']:.1f}%; Rc {rb:.2f} -> {ra:.2f}; "
            f"new-infection ratio months 10-31 = {cen['incidence_ratio_m10_31']:.2f} "
            f"({row['incidence_ratio_m10_31_lo']:.2f}-{row['incidence_ratio_m10_31_hi']:.2f}); "
            f"prevalence {100 * target[k]:.1f}% -> {100 * cen['prev_m10']:.1f}% at 10 months, "
            f"{100 * cen['prev_m31']:.1f}% at 31 months")
    pd.DataFrame(rows).to_csv(TABLES / "sq3_stop_results.csv", index=False)
    pd.concat(curves).to_csv(TABLES / "sq3_stop_curves.csv", index=False)
    log(f"observed (Namuganga et al. 2021, Lango sites): incidence rate ratio months 10-31 = {OBSERVED['irr']} "
        f"({OBSERVED['lo']}-{OBSERVED['hi']})")
    (TABLES / "sq3_stop_log.txt").write_text("\n".join(LOG), encoding="utf-8")


if __name__ == "__main__":
    main()
