"""Step 4, sub-question 1: logistic regression of malaria infection on child, household and
environmental factors, with the agreed assumption checks.

Run with:  cd Code && uv run python 12_sq1_logistic.py   (after 04_merge_env.py)

Reads   outputs/data/analysis.parquet
Writes  outputs/tables/sq1_*.csv and outputs/tables/sq1_log.txt (see the end of main())

Method agreed with the user (Appendix > Analysis > Sub-question 1):
- Sample: the 7,053 children minus the 4 whose wall material is "other" -> 7,049.
- Outcome hml32 (microscopy). Ordinary (unweighted) maximum-likelihood logistic regression,
  cluster-robust standard errors clustered on the 316 primary sampling units (hv001).
- Factors: age (12-month bands, ref 0-11), sex (ref male), treated net (ref no), IRS (ref no;
  yes; don't know), wealth quintile (ref poorest), residence (ref urban), finished floor /
  wall / roof (ref not finished), and per 1 SD: rainfall month before, rainfall two months
  before, soil moisture, day and night land surface temperature month before, NDVI, altitude.
  Dropped as near-duplicates: temperatures two months before, EVI.
- Linearity rule fixed in advance: each continuous factor is tested against a restricted
  cubic spline (4 knots, 5/35/65/95th percentiles) with a cluster-robust Wald test on the
  non-linear terms; if p < 0.01 the factor enters as quartiles instead. Box-Tidwell
  (x*ln x) is reported alongside.
- Checks: separation (complete and quasi-complete), VIF, events per parameter,
  cluster-robust vs conventional SEs, night temperature with day temperature removed.
- Ranking: joint cluster-robust Wald chi-square per factor. Hypothesis 1: joint Wald test
  that every coefficient except the intercept is zero.
- Check, not the main model: survey-weighted (pseudo-ML) logistic regression, weight
  hv005/1e6 normalised to mean 1, sandwich SEs clustered on hv001; strata not used.
"""

from __future__ import annotations

import io
import sys
import warnings
from contextlib import redirect_stdout
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

CODE = Path(__file__).resolve().parent
DATA = CODE / "outputs" / "data" / "analysis.parquet"
TABLES = CODE / "outputs" / "tables"
P_NONLINEAR = 0.01

CONTINUOUS = {
    "precip_lag1": "Rainfall, month before",
    "precip_lag2": "Rainfall, two months before",
    "soil_moisture": "Soil moisture, month before",
    "temp_day_lag1": "Day surface temperature, month before",
    "temp_night_lag1": "Night surface temperature, month before",
    "ndvi_lag1": "Vegetation (NDVI), month before",
    "ALT_DEM": "Altitude",
}


# ----------------------------------------------------------------------------- design
def load() -> pd.DataFrame:
    d = pd.read_parquet(DATA)
    d = d[d["wall_finished"].notna()].reset_index(drop=True)
    d["age_band"] = (d["hml16a"] // 12).clip(upper=4).astype(int)
    d["irs"] = d["hv253"].astype("float").map({0.0: "no", 1.0: "yes"}).fillna("dont_know")
    return d


def categorical_block(d: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Dummy columns for the categorical factors, and a map factor -> its columns."""
    X, factors = pd.DataFrame(index=d.index), {}
    def add(factor, cols):
        for name, s in cols.items():
            X[name] = s.astype(float)
        factors[factor] = list(cols)
    add("Age (ref. 0–11 months)", {f"Age {lo}–{lo + 11} months": d["age_band"] == b
                                   for b, lo in [(1, 12), (2, 24), (3, 36), (4, 48)]})
    add("Sex (ref. male)", {"Female": d["hv104"] == 2})
    add("Slept under a treated net (ref. no)", {"Slept under a treated net": d["hml19"] == 1})
    add("Dwelling sprayed, IRS (ref. no)", {"IRS: yes": d["irs"] == "yes", "IRS: don't know": d["irs"] == "dont_know"})
    add("Wealth quintile (ref. poorest)", {f"Wealth: {n}": d["hv270"] == q
                                           for q, n in [(2, "poorer"), (3, "middle"), (4, "richer"), (5, "richest")]})
    add("Residence (ref. urban)", {"Rural": d["hv025"] == 2})
    add("Floor (ref. not finished)", {"Finished floor": d["floor_finished"] == 1})
    add("Wall (ref. not finished)", {"Finished wall": d["wall_finished"] == 1})
    add("Roof (ref. not finished)", {"Finished roof": d["roof_finished"] == 1})
    return X, factors


def standardised(d: pd.DataFrame, cols) -> pd.DataFrame:
    return pd.DataFrame({CONTINUOUS[c] + " (per SD)": (d[c] - d[c].mean()) / d[c].std() for c in cols})


def quartiles(d: pd.DataFrame, col: str) -> pd.DataFrame:
    q = pd.qcut(d[col], 4, labels=False)
    return pd.DataFrame({f"{CONTINUOUS[col]}: quartile {k + 1}": (q == k).astype(float) for k in (1, 2, 3)})


def rcs_nonlinear(x: pd.Series, knots: np.ndarray) -> pd.DataFrame:
    """Non-linear terms of a restricted cubic spline (Harrell), k knots -> k-2 terms."""
    k, t = len(knots), knots
    pos = lambda u: np.clip(u, 0, None) ** 3
    out = {}
    for j in range(k - 2):
        f = (pos(x - t[j]) - pos(x - t[k - 2]) * (t[k - 1] - t[j]) / (t[k - 1] - t[k - 2])
             + pos(x - t[k - 1]) * (t[k - 2] - t[j]) / (t[k - 1] - t[k - 2]))
        out[f"rcs{j + 1}"] = f / (t[k - 1] - t[0]) ** 2
    return pd.DataFrame(out, index=x.index)


# ----------------------------------------------------------------------------- fitting
def fit(y, X, groups, weights=None):
    Xc = sm.add_constant(X, has_constant="add")
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        if weights is None:
            m = sm.Logit(y, Xc).fit(disp=0, maxiter=200, cov_type="cluster", cov_kwds={"groups": groups})
        else:
            m = sm.GLM(y, Xc, family=sm.families.Binomial(), var_weights=weights).fit(
                cov_type="cluster", cov_kwds={"groups": groups})
    msgs = sorted({str(x.message) for x in w if "converge" in str(x.message).lower() or "separation" in str(x.message).lower()})
    return m, msgs


def wald(m, cols) -> tuple[float, int, float]:
    names = list(m.params.index)
    R = np.zeros((len(cols), len(names)))
    for i, c in enumerate(cols):
        R[i, names.index(c)] = 1
    t = m.wald_test(R, scalar=True)
    return float(t.statistic), len(cols), float(t.pvalue)


def table(m, label="") -> pd.DataFrame:
    ci = m.conf_int()
    t = pd.DataFrame({"term": m.params.index, "coef": m.params.values, "se": m.bse.values,
                      "aOR": np.exp(m.params.values), "ci_low": np.exp(ci[0].values),
                      "ci_high": np.exp(ci[1].values), "p": m.pvalues.values})
    return t[t["term"] != "const"].reset_index(drop=True)


# ----------------------------------------------------------------------------- main
def main() -> None:
    TABLES.mkdir(parents=True, exist_ok=True)
    d = load()
    y, g = d["hml32"].astype(float), d["hv001"]
    print(f"sample: {len(d):,} children (7,053 minus {7053 - len(d)} with wall 'other'), "
          f"{int(y.sum())} positive, {g.nunique()} clusters")

    Xcat, factors = categorical_block(d)

    # 1. Separation: events and non-events in every category level
    sep = []
    for factor, cols in factors.items():
        ref = (Xcat[cols].sum(axis=1) == 0)
        for name, mask in [("reference", ref)] + [(c, Xcat[c] == 1) for c in cols]:
            sep.append({"factor": factor, "level": name, "children": int(mask.sum()),
                        "positive": int(y[mask].sum()), "negative": int((1 - y[mask]).sum())})
    sep = pd.DataFrame(sep)
    sep.to_csv(TABLES / "sq1_separation.csv", index=False)
    zero = sep[(sep["positive"] == 0) | (sep["negative"] == 0)]
    print(f"\n[separation] levels with no positives or no negatives: {len(zero)}")
    print("  sparsest levels by positives:\n" + sep.nsmallest(4, "positive").to_string(index=False))

    # 2. Linearity in the logit, each continuous factor in turn (others linear)
    base = pd.concat([Xcat, standardised(d, CONTINUOUS)], axis=1)
    lin = []
    for c, label in CONTINUOUS.items():
        x = d[c].astype(float)
        knots = np.quantile(x, [0.05, 0.35, 0.65, 0.95])
        nl = rcs_nonlinear((x - x.mean()) / x.std(), (knots - x.mean()) / x.std())
        nl.columns = [f"{c}_{n}" for n in nl.columns]
        m_s, _ = fit(y, pd.concat([base, nl], axis=1), g)
        stat, df, p = wald(m_s, list(nl.columns))
        bt = pd.Series(x * np.log(x), name=f"{c}_xlnx")
        m_b, _ = fit(y, pd.concat([base, (bt - bt.mean()) / bt.std()], axis=1), g)
        _, _, p_bt = wald(m_b, [bt.name])
        lin.append({"factor": label, "column": c, "knots": ", ".join(f"{k:.3g}" for k in knots),
                    "spline_wald_chi2": stat, "spline_df": df, "spline_p": p, "box_tidwell_p": p_bt,
                    "enters_as": "quartiles" if p < P_NONLINEAR else "linear per SD"})
    lin = pd.DataFrame(lin)
    lin.to_csv(TABLES / "sq1_linearity.csv", index=False)
    print("\n[linearity in the logit] restricted cubic spline (4 knots) vs straight line, cluster-robust Wald:")
    print(lin[["factor", "spline_wald_chi2", "spline_df", "spline_p", "box_tidwell_p", "enters_as"]]
          .round(4).to_string(index=False))

    # 3. Final design under the pre-agreed rule
    to_quart = lin.loc[lin["enters_as"] == "quartiles", "column"].tolist()
    lin_cols = [c for c in CONTINUOUS if c not in to_quart]
    X = pd.concat([Xcat, standardised(d, lin_cols)] + [quartiles(d, c) for c in to_quart], axis=1)
    for c in lin_cols:
        factors[CONTINUOUS[c] + " (per SD)"] = [CONTINUOUS[c] + " (per SD)"]
    for c in to_quart:
        factors[CONTINUOUS[c] + " (ref. lowest quartile)"] = [f"{CONTINUOUS[c]}: quartile {k}" for k in (2, 3, 4)]

    # 4. VIF and events per parameter on the final design
    R = np.corrcoef(X.values, rowvar=False)
    vif = pd.Series(np.diag(np.linalg.inv(R)), index=X.columns, name="VIF")
    vif.to_csv(TABLES / "sq1_vif.csv")
    n_par = X.shape[1]
    print(f"\n[VIF] max {vif.max():.2f} ({vif.idxmax()}); above 5: {vif[vif > 5].round(2).to_dict()}")
    print(f"[events per parameter] {int(y.sum())} / {n_par} = {y.sum() / n_par:.1f}")

    # 5. Main model
    m, msgs = fit(y, X, g)
    coef = table(m)
    coef.to_csv(TABLES / "sq1_coefficients.csv", index=False)
    print(f"\n[main model] converged: {m.mle_retvals['converged']}; warnings: {msgs or 'none'}")
    print(f"  n = {int(m.nobs):,}; pseudo-R2 (McFadden) = {m.prsquared:.3f}; "
          f"max |coef| = {coef['coef'].abs().max():.2f}; max SE = {coef['se'].max():.2f}")
    print(coef.assign(**{c: coef[c].round(3) for c in ["aOR", "ci_low", "ci_high"]})
          [["term", "aOR", "ci_low", "ci_high", "p"]].to_string(index=False))

    # 6. Hypothesis 1 and ranking
    h1 = wald(m, list(X.columns))
    print(f"\n[hypothesis 1] joint Wald chi2 = {h1[0]:.1f}, df = {h1[1]}, p = {h1[2]:.3g}")
    rank = pd.DataFrame([{"factor": f, "wald_chi2": s, "df": k, "p": p}
                         for f, cols in factors.items() for s, k, p in [wald(m, cols)]])
    rank = rank.sort_values("wald_chi2", ascending=False).reset_index(drop=True)
    rank.index += 1
    rank.to_csv(TABLES / "sq1_factor_ranking.csv", index_label="rank")
    pd.DataFrame([{"test": "all coefficients = 0", "wald_chi2": h1[0], "df": h1[1], "p": h1[2],
                   "n": int(m.nobs), "positive": int(y.sum()), "clusters": g.nunique()}]
                 ).to_csv(TABLES / "sq1_hypothesis1.csv", index=False)
    print("[ranking by joint Wald chi2]\n" + rank.round(4).to_string())

    # 7. Cluster-robust vs conventional SEs
    m_conv = sm.Logit(y, sm.add_constant(X)).fit(disp=0, maxiter=200)
    se = pd.DataFrame({"term": coef["term"], "se_cluster": coef["se"].values,
                       "se_conventional": m_conv.bse.drop("const").values})
    se["ratio"] = se["se_cluster"] / se["se_conventional"]
    se.to_csv(TABLES / "sq1_se_comparison.csv", index=False)
    print(f"\n[SE] cluster-robust / conventional: median {se['ratio'].median():.2f}, "
          f"range {se['ratio'].min():.2f}–{se['ratio'].max():.2f}")

    # 8. Night temperature stability with day temperature removed
    night, day = CONTINUOUS["temp_night_lag1"] + " (per SD)", CONTINUOUS["temp_day_lag1"] + " (per SD)"
    if night in X and day in X:
        m_nd, _ = fit(y, X.drop(columns=day), g)
        t_nd = table(m_nd).set_index("term").loc[night]
        t_m = coef.set_index("term").loc[night]
        print(f"[night temperature] aOR {t_m['aOR']:.3f} ({t_m['ci_low']:.3f}–{t_m['ci_high']:.3f}) with day temperature; "
              f"{t_nd['aOR']:.3f} ({t_nd['ci_low']:.3f}–{t_nd['ci_high']:.3f}) without")

    # 9. Survey-weighted check
    w = d["hv005"] / 1e6
    w = w / w.mean()
    m_w, msgs_w = fit(y, X, g, weights=w)
    tw = table(m_w)
    comp = coef[["term", "aOR", "ci_low", "ci_high", "p"]].merge(
        tw[["term", "aOR", "ci_low", "ci_high", "p"]], on="term", suffixes=("", "_weighted"))
    comp.to_csv(TABLES / "sq1_weighted_vs_unweighted.csv", index=False)
    flip = comp[(comp["aOR"] - 1) * (comp["aOR_weighted"] - 1) < 0]
    sig_change = comp[(comp["p"] < 0.05) != (comp["p_weighted"] < 0.05)]
    print(f"\n[weighted check] warnings: {msgs_w or 'none'}; terms changing direction: {flip['term'].tolist()}; "
          f"terms changing side of p = 0.05: {sig_change['term'].tolist()}")


if __name__ == "__main__":
    buf = io.StringIO()
    with redirect_stdout(buf):
        main()
    (TABLES / "sq1_log.txt").write_text(buf.getvalue(), encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stdout.write(buf.getvalue())
