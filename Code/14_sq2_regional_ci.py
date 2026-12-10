"""Step 4, sub-question 2: regional malaria prevalence with survey-design 95% confidence
intervals, and the test of hypothesis 2 (equal prevalence in all 15 regions).

Run with:  cd Code && uv run python 14_sq2_regional_ci.py   (after 03_merge_gps.py and 09_regional_prevalence.py)

Reads   outputs/data/02_pr_hr_ge.parquet  (all 7,780 tested children: the full survey design)
        outputs/tables/regional_prevalence.csv  (step 3 point estimates, for a consistency check)
Writes  outputs/tables/sq2_regional_ci.csv, sq2_hypothesis2.csv, sq2_design_check.csv, sq2_log.txt

Method agreed with the user:
- Domain estimation. The design is the full sample: strata hv022 (16), PSUs hv001 (340),
  weight hv005/1e6. The domain is the 7,053 children in clusters with a location; children
  outside it contribute zero, so their PSUs and strata stay in the variance calculation.
- Prevalence per region = ratio estimator sum(w*y*D)/sum(w*D), D = in domain and in region.
- Variance by Taylor linearisation: z_i = w_i D_i (y_i - p) / sum(w D); PSU totals of z;
  var = sum_h n_h/(n_h - 1) * sum_i (z_hi - mean_h z)^2 (with-replacement approximation).
- 95% CI on the logit scale, t quantile with design degrees of freedom = PSUs - strata.
- Hypothesis 2: design-based adjusted Wald F test that all 15 prevalences are equal.
- Second route: survey-weighted logistic regression of infection on region (cluster-robust,
  hv001) on the domain; its fitted regional prevalences must equal the ratio estimates, and
  its joint Wald test of the 14 region terms is reported beside the design-based F.
"""

from __future__ import annotations

import io
import sys
from contextlib import redirect_stdout
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

CODE = Path(__file__).resolve().parent
DATA = CODE / "outputs" / "data" / "02_pr_hr_ge.parquet"
STEP3 = CODE / "outputs" / "tables" / "regional_prevalence.csv"
TABLES = CODE / "outputs" / "tables"

REGIONS = {1: "Kampala", 2: "South Buganda", 3: "North Buganda", 4: "Busoga", 5: "Bukedi", 6: "Bugisu",
           7: "Teso", 8: "Karamoja", 9: "Lango", 10: "Acholi", 11: "West Nile", 12: "Bunyoro",
           13: "Tooro", 14: "Ankole", 15: "Kigezi"}


def psu_totals(d: pd.DataFrame, z: np.ndarray) -> pd.DataFrame:
    t = pd.DataFrame({"stratum": d["hv022"].values, "psu": d["hv001"].values, "z": z})
    return t.groupby(["stratum", "psu"], as_index=False)["z"].sum()


def linearised_cov(d: pd.DataFrame, Z: np.ndarray) -> np.ndarray:
    """Covariance of several ratio estimates from their linearised variables (columns of Z)."""
    k = Z.shape[1]
    tot = pd.DataFrame(Z, columns=range(k))
    tot["stratum"], tot["psu"] = d["hv022"].values, d["hv001"].values
    tot = tot.groupby(["stratum", "psu"]).sum()
    V = np.zeros((k, k))
    for _, g in tot.groupby(level="stratum"):
        n_h = len(g)
        dev = g.values - g.values.mean(axis=0)
        V += n_h / (n_h - 1) * dev.T @ dev
    return V


def main() -> None:
    TABLES.mkdir(parents=True, exist_ok=True)
    d = pd.read_parquet(DATA).reset_index(drop=True)
    w = (d["hv005"] / 1e6).values
    y = d["hml32"].values.astype(float)
    dom = d["LATNUM"].notna().values

    # Design checks
    per_stratum = d.groupby("hv022")["hv001"].nunique()
    n_psu, n_strata = d["hv001"].nunique(), d["hv022"].nunique()
    ddf = n_psu - n_strata
    pd.DataFrame({"stratum": per_stratum.index, "psus": per_stratum.values}).to_csv(TABLES / "sq2_design_check.csv", index=False)
    print(f"design: {len(d):,} children, {n_strata} strata, {n_psu} PSUs; design df = {ddf}")
    print(f"PSUs per stratum: {per_stratum.min()}–{per_stratum.max()}; strata with a single PSU: {(per_stratum < 2).sum()}")
    print(f"domain (located): {dom.sum():,} children, {d.loc[dom, 'hv001'].nunique()} PSUs, {int(y[dom].sum())} positive")

    # Ratio estimates and linearised variables, one column per region
    codes = sorted(REGIONS)
    P, Z = [], []
    for r in codes:
        D = dom & (d["hv024"].values == r)
        p = (w * y * D).sum() / (w * D).sum()
        P.append(p)
        Z.append(w * D * (y - p) / (w * D).sum())
    P, Z = np.array(P), np.column_stack(Z)
    V = linearised_cov(d, Z)
    se = np.sqrt(np.diag(V))
    tq = stats.t.ppf(0.975, ddf)
    se_logit = se / (P * (1 - P))
    lo = 1 / (1 + np.exp(-(np.log(P / (1 - P)) - tq * se_logit)))
    hi = 1 / (1 + np.exp(-(np.log(P / (1 - P)) + tq * se_logit)))

    # National (domain) prevalence for reference
    Dn = dom
    pn = (w * y * Dn).sum() / (w * Dn).sum()
    sen = np.sqrt(linearised_cov(d, (w * Dn * (y - pn) / (w * Dn).sum())[:, None])[0, 0])
    sln = sen / (pn * (1 - pn))
    lon, hin = [1 / (1 + np.exp(-(np.log(pn / (1 - pn)) + s * tq * sln))) for s in (-1, 1)]

    # Design effect: design variance over simple-random-sample variance of the same estimate
    sub = d[dom]
    counts = sub.groupby("hv024").agg(children=("hml32", "size"), clusters=("hv001", "nunique"),
                                      positive=("hml32", "sum"))
    t = pd.DataFrame({"hv024": codes, "region": [REGIONS[r] for r in codes], "pct": 100 * P, "se_pct": 100 * se,
                      "ci_low": 100 * lo, "ci_high": 100 * hi}).merge(counts, left_on="hv024", right_index=True)
    t["deff"] = (t["se_pct"] / 100) ** 2 / (P * (1 - P) / t["children"])
    t = t.sort_values("pct", ascending=False).reset_index(drop=True)
    t.to_csv(TABLES / "sq2_regional_ci.csv", index=False)

    # Consistency with step 3 point estimates
    s3 = pd.read_csv(STEP3).set_index("region")["pct_weighted"]
    gap = (t.set_index("region")["pct"] - s3).abs().max()
    print(f"\nmax difference from step 3 weighted prevalences: {gap:.2e} percentage points")
    print(f"national (domain) prevalence: {100 * pn:.2f}% (95% CI {100 * lon:.2f}–{100 * hin:.2f})")
    print("\nregional prevalence, survey-design 95% CI (logit scale):")
    print(t[["region", "children", "clusters", "positive", "pct", "ci_low", "ci_high", "deff"]].round(2).to_string(index=False))

    # Hypothesis 2: equal prevalence in all regions (contrasts against the first region)
    k = len(P)
    C = np.hstack([-np.ones((k - 1, 1)), np.eye(k - 1)])
    cp = C @ P
    W = float(cp @ np.linalg.solve(C @ V @ C.T, cp))
    q = k - 1
    F = W * (ddf - q + 1) / (ddf * q)
    pF = float(stats.f.sf(F, q, ddf - q + 1))
    print(f"\n[hypothesis 2, design-based] Wald X2 = {W:.1f} on {q} df; adjusted F = {F:.2f} on ({q}, {ddf - q + 1}) df; p = {pF:.3g}")

    # Second route: survey-weighted logistic regression on the domain
    dd = d[dom].reset_index(drop=True)
    X = pd.get_dummies(dd["hv024"].map(REGIONS), drop_first=False).astype(float)
    ref = "Kampala"
    X = X.drop(columns=ref)
    ww = dd["hv005"] / 1e6
    m = sm.GLM(dd["hml32"].astype(float), sm.add_constant(X), family=sm.families.Binomial(),
               var_weights=ww / ww.mean()).fit(cov_type="cluster", cov_kwds={"groups": dd["hv001"]})
    fitted = {ref: 1 / (1 + np.exp(-m.params["const"]))}
    for c in X.columns:
        fitted[c] = 1 / (1 + np.exp(-(m.params["const"] + m.params[c])))
    gap2 = max(abs(100 * fitted[r] - t.set_index("region").loc[r, "pct"]) for r in fitted)
    R = np.zeros((len(X.columns), len(m.params)))
    for i, c in enumerate(X.columns):
        R[i, list(m.params.index).index(c)] = 1
    wt = m.wald_test(R, scalar=True)
    print(f"[second route] weighted logistic regression: fitted regional prevalences match the ratio estimates "
          f"to {gap2:.2e} points; joint Wald chi2 = {float(wt.statistic):.1f} on {len(X.columns)} df, p = {float(wt.pvalue):.3g}")

    pd.DataFrame([{"test": "all 15 regional prevalences equal", "wald_chi2": W, "df": q, "F": F, "df1": q,
                   "df2": ddf - q + 1, "p": pF, "second_route_chi2": float(wt.statistic), "second_route_p": float(wt.pvalue),
                   "national_pct": 100 * pn, "national_ci_low": 100 * lon, "national_ci_high": 100 * hin,
                   "children": int(dom.sum()), "clusters_in_domain": int(d.loc[dom, 'hv001'].nunique()),
                   "design_psus": n_psu, "design_strata": n_strata}]).to_csv(TABLES / "sq2_hypothesis2.csv", index=False)


if __name__ == "__main__":
    buf = io.StringIO()
    with redirect_stdout(buf):
        main()
    (TABLES / "sq2_log.txt").write_text(buf.getvalue(), encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stdout.write(buf.getvalue())
