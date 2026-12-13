"""Step 4, sub-question 3: nullclines of the compartmental model, exported for the phase-plane figure.

Run with:  cd Code && uv run python 19b_sq3_nullclines.py   (after 19_sq3_transmission_seis.py)

Reads   outputs/data/analysis.parquet, outputs/tables/sq1_coefficients.csv, sq2_regional_ci.csv,
        sq3_region_levers.csv, sq3_seis_results.csv (to check that this recalibration matches the model run)
Writes  outputs/tables/sq3_seis_nullclines.csv

Central parameters only, deterministic: the same calibration as 19_sq3_transmission_seis.py, asserted to reproduce
its exported R_c for every region and scenario before anything is written.

Plane: share of children infected (x) against share of mosquitoes infectious (I_v), both in %.
- Children's nullcline: for a fixed I_v, children settle at x(u) with u = theta I_v / P. Exact.
- Mosquitoes' nullcline: for children at the steady-state shape that gives prevalence x(u), mosquitoes settle at
  I_v = P K X(u) / (K X(u) + 1). Approximate during the transient, because X depends on how infection is spread
  across children, not only on its average.
Both are traced as parametric curves in u. They cross at the equilibrium.
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
CODE = Path(__file__).resolve().parent
sys.path.insert(0, str(CODE))
m19 = importlib.import_module("19_sq3_transmission_seis")
h18 = m19.h18
TABLES = CODE / "outputs" / "tables"
REGIONS = ["Karamoja"]


def main() -> None:
    p = m19.CENTRAL
    alpha = h18.alpha_from_abstract()
    d = pd.read_parquet(m19.DATA)
    gt = h18.group_table(d)
    ci = pd.read_csv(TABLES / "sq2_regional_ci.csv")[["hv024", "pct"]]
    reg = gt.merge(ci, on="hv024").sort_values("hv024").reset_index(drop=True)
    W = reg[[f"w{i}{r}" for i, r in h18.GROUPS]].to_numpy()
    N = reg[[f"n{i}{r}" for i, r in h18.GROUPS]].to_numpy()
    target = reg["pct"].to_numpy() / 100
    coef = pd.read_csv(TABLES / "sq1_coefficients.csv").set_index("term")["coef"]
    tlo = np.array([coef["IRS: yes"], coef["Finished roof"]])
    lev = pd.read_csv(TABLES / "sq3_region_levers.csv")
    roof_target = float(lev.loc[lev["region"] == "All regions", "pct_finished_roof"].iloc[0]) / 100
    scen = h18.scenario_weights(W, roof_target)
    K = p["a"] * p["c"] / p["g"]
    P = (1 / p["v"]) / (1 / p["v"] + p["g"])
    model = m19.Model(alpha, p["r"] * p["prepatent"], K)
    eps, _ = m19.calibrate_eps(model, tlo, target, W, N)
    _, theta = model.calibrate(target, W, eps)

    exported = pd.read_csv(TABLES / "sq3_seis_results.csv").set_index("region")
    for sc in m19.SCENARIOS:
        rc = model.repro(theta, scen[sc], eps)
        assert np.allclose(rc, exported.loc[reg["region"], f"Rc_{sc}"].to_numpy(), rtol=1e-6), sc
    print("recalibration matches the exported R_c for all regions and scenarios")

    u = np.logspace(-6, 4, 1500)
    rows = []
    for rn in REGIONS:
        k = int(reg.index[reg["region"] == rn][0])
        for sc in m19.SCENARIOS:
            w = scen[sc][[k]]
            for uu in u:
                uv = np.array([uu])
                x = float((w * model.grp(uv, eps)).sum())
                X = float(model.X(uv, eps, w)[0])
                rows.append({"region": rn, "scenario": sc, "u": uu, "children_I_pct": 100 * x,
                             "children_nullcline_mosq_I_pct": 100 * uu * P / theta[k],
                             "mosq_nullcline_mosq_I_pct": 100 * P * K * X / (K * X + 1)})
            prev, ueq, rc = model.equilibrium(theta[[k]], w, eps)
            print(f"{rn} {sc}: R_c {rc[0]:.3f}, equilibrium {100 * prev[0]:.3f}% children, "
                  f"{100 * ueq[0] * P / theta[k]:.3f}% mosquitoes")
    pd.DataFrame(rows).to_csv(TABLES / "sq3_seis_nullclines.csv", index=False)
    print(f"wrote {TABLES / 'sq3_seis_nullclines.csv'}")


if __name__ == "__main__":
    main()
