"""Step 1, describing pass: what is in each source file in Attachments/.

Run with:  cd Code && uv run python 01_describe_sources.py

Reads (never modifies) every data file in ../Attachments/ and writes:
  outputs/01_describe/describe.txt          - the description printed below
  outputs/01_describe/PR_variables.csv      - every variable in UGPR7IFL.DTA: name, label, non-missing count
  outputs/01_describe/HR_variables.csv      - the same for UGHR7IFL.DTA
  outputs/01_describe/GE_clusters.csv       - the attribute table of UGGE7IFL.shp

Describes shape, columns, labels, units, coverage and completeness. It deliberately
computes no relationship between variables: this pass draws no conclusions.
"""

from __future__ import annotations

import io
import sys
from contextlib import redirect_stdout
from pathlib import Path

import geopandas as gpd
import pandas as pd

CODE = Path(__file__).resolve().parent
ATT = CODE.parent / "Attachments"
OUT = CODE / "outputs" / "01_describe"
OUT.mkdir(parents=True, exist_ok=True)

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)
pd.set_option("display.max_rows", 200)

# Variables a malaria risk analysis would plausibly draw on. Listed here only so
# their coding and completeness are described; listing them chooses nothing.
PR_KEY = [
    "hv000", "hv001", "hv002", "hvidx", "hv005", "hv006", "hv007", "hv008", "hv021",
    "hv022", "hv023", "hv024", "hv025", "shdistrict", "hv102", "hv103", "hv104", "hv105",
    "hc1", "hv042", "hml32", "hml33", "hml35", "hml12", "hml10", "hml16", "hml20",
    "hv253", "hv270", "hv271", "hc56", "hc57",
]
HR_KEY = [
    "hv001", "hv002", "hv005", "hv009", "hv014", "hv024", "hv025", "shdistrict",
    "hv201", "hv205", "hv206", "hv213", "hv214", "hv215", "hv253", "hv270", "hv271",
    "hml1", "hml2",
]


def read_dta(path: Path):
    with pd.io.stata.StataReader(path) as r:
        df = r.read(convert_categoricals=False).copy()
        var_labels = r.variable_labels()
        val_labels = r.value_labels()
        lbl_names = dict(zip(df.columns, r._lbllist))  # value-label set attached to each column
    return df, var_labels, val_labels, lbl_names


def catalogue(df: pd.DataFrame, var_labels: dict) -> pd.DataFrame:
    return pd.DataFrame({
        "variable": df.columns,
        "label": [var_labels.get(c, "") for c in df.columns],
        "dtype": [str(t) for t in df.dtypes],
        "non_missing": df.notna().sum().values,
        "pct_non_missing": (100 * df.notna().mean()).round(1).values,
    })


def describe_var(df, name, var_labels, val_labels, lbl_names):
    if name not in df.columns:
        print(f"  {name:<11} NOT IN FILE")
        return
    s = df[name]
    lbl = var_labels.get(name, "")
    n = s.notna().sum()
    print(f"  {name:<11} {lbl!r}  non-missing {n:,} of {len(s):,}")
    vl = val_labels.get(lbl_names.get(name, ""), {})
    if vl and s.nunique() <= 40:
        vc = s.value_counts(dropna=False).sort_index()
        for code, cnt in vc.items():
            print(f"      {code!s:>6} {vl.get(code, '') if pd.notna(code) else '(missing)':<45} {cnt:>7,}")
    elif pd.api.types.is_numeric_dtype(s):
        print(f"      min {s.min()}  max {s.max()}  distinct {s.nunique():,}")
    else:
        print(f"      distinct {s.nunique():,}; e.g. {list(s.dropna().unique()[:5])}")


def main() -> None:
    # ---------------- Person recode ----------------
    print("=" * 90)
    print("UGPR7IFL.DTA  (household member / person recode)")
    print("=" * 90)
    pr, pr_vl, pr_val, pr_ln = read_dta(ATT / "UGPR7IFL.DTA")
    print(f"shape: {pr.shape[0]:,} rows x {pr.shape[1]:,} columns")
    catalogue(pr, pr_vl).to_csv(OUT / "PR_variables.csv", index=False)
    print("survey identifier hv000:", pr["hv000"].unique())
    dup = pr.duplicated(["hv001", "hv002", "hvidx"]).sum()
    print(f"duplicate (hv001, hv002, hvidx) keys: {dup}")
    print(f"clusters: {pr['hv001'].nunique()}  households: {pr[['hv001','hv002']].drop_duplicates().shape[0]:,}")
    print("interview year x month (hv007, hv006), persons:")
    print(pr.groupby(["hv007", "hv006"]).size().to_string())
    print("\nkey variables:")
    for v in PR_KEY:
        describe_var(pr, v, pr_vl, pr_val, pr_ln)
    hml = [c for c in pr.columns if c.startswith("hml")]
    print("\nall hml* (malaria module) variables in PR:")
    for c in hml:
        print(f"  {c:<10} {pr_vl.get(c,'')!r:<60} non-missing {pr[c].notna().sum():,}")

    # ---------------- Household recode ----------------
    print("\n" + "=" * 90)
    print("UGHR7IFL.DTA  (household recode)")
    print("=" * 90)
    hr, hr_vl, hr_val, hr_ln = read_dta(ATT / "UGHR7IFL.DTA")
    print(f"shape: {hr.shape[0]:,} rows x {hr.shape[1]:,} columns")
    catalogue(hr, hr_vl).to_csv(OUT / "HR_variables.csv", index=False)
    print("survey identifier hv000:", hr["hv000"].unique())
    print(f"duplicate (hv001, hv002) keys: {hr.duplicated(['hv001','hv002']).sum()}")
    print(f"clusters: {hr['hv001'].nunique()}")
    print("\nkey variables:")
    for v in HR_KEY:
        describe_var(hr, v, hr_vl, hr_val, hr_ln)
    irs = [c for c in hr.columns if any(k in hr_vl.get(c, "").lower() for k in ("spray", "irs"))]
    print("\nHR variables whose label mentions spraying / IRS:")
    for c in irs:
        print(f"  {c:<10} {hr_vl.get(c,'')!r:<60} non-missing {hr[c].notna().sum():,}")
    hh_pr = pr[["hv001", "hv002"]].drop_duplicates()
    m = hh_pr.merge(hr[["hv001", "hv002"]], how="outer", indicator=True)["_merge"].value_counts()
    print("\nhouseholds: PR vs HR key match:\n" + m.to_string())

    # ---------------- GPS clusters ----------------
    print("\n" + "=" * 90)
    print("UGGE7IFL.shp  (cluster GPS points)")
    print("=" * 90)
    ge = gpd.read_file(ATT / "UGGE7IFL" / "UGGE7IFL.shp")
    print(f"rows: {len(ge)}  CRS: {ge.crs}  geometry types: {ge.geom_type.unique()}")
    print("columns:", list(ge.columns))
    ge.drop(columns="geometry").to_csv(OUT / "GE_clusters.csv", index=False)
    print("DHSYEAR:", ge["DHSYEAR"].unique(), " DHSCC:", ge["DHSCC"].unique())
    print("SOURCE counts:\n" + ge["SOURCE"].value_counts().to_string())
    print("URBAN_RURA counts:\n" + ge["URBAN_RURA"].value_counts().to_string())
    zero = (ge["LATNUM"] == 0) & (ge["LONGNUM"] == 0)
    print(f"clusters at (0,0): {zero.sum()}  DHSCLUST of these: {sorted(ge.loc[zero,'DHSCLUST'].astype(int))}")
    ok = ge[~zero]
    print(f"LATNUM range {ok['LATNUM'].min():.3f} .. {ok['LATNUM'].max():.3f};  LONGNUM range {ok['LONGNUM'].min():.3f} .. {ok['LONGNUM'].max():.3f}")
    for alt in ("ALT_GPS", "ALT_DEM"):
        a = ge[alt]
        print(f"{alt}: code 9999 in {(a == 9999).sum()} rows; other values {a[a != 9999].min()} .. {a[a != 9999].max()} m")
    print("DHSREGNA counts:\n" + ge["DHSREGNA"].value_counts().to_string())
    pr_cl = set(pr["hv001"].unique()); ge_cl = set(ge["DHSCLUST"].astype(int))
    print(f"PR clusters not in GE: {sorted(pr_cl - ge_cl)};  GE clusters not in PR: {sorted(ge_cl - pr_cl)}")

    # ---------------- Region polygons ----------------
    print("\n" + "=" * 90)
    print("Region/UDHS_Regions_2019.shp  (region boundaries)")
    print("=" * 90)
    rg = gpd.read_file(ATT / "Region" / "UDHS_Regions_2019.shp")
    print(f"rows: {len(rg)}  CRS: {rg.crs}  geometry types: {rg.geom_type.unique()}")
    print(rg.drop(columns="geometry").to_string())
    print("PR hv024 region labels:", pr_val.get(pr_ln.get("hv024", ""), {}))

    # ---------------- Derived CSVs ----------------
    for fname in ("malaria_points_for_gee.csv", "Uganda_Malaria_Env_Full.csv"):
        print("\n" + "=" * 90)
        print(fname)
        print("=" * 90)
        if not (ATT / fname).exists():
            # The old two-column export was removed by the user's decision (Appendix, Analysis Log);
            # its description as run on 2026-11-12 is recorded in Appendix.md (Data Summary, Analysis Log).
            print("not present in Attachments/ (removed); skipped")
            continue
        d = pd.read_csv(ATT / fname)
        print(f"shape: {d.shape[0]:,} rows x {d.shape[1]} columns")
        print(d.dtypes.to_string())
        print("missing per column:\n" + d.isna().sum().to_string())
        print(d.drop(columns=[c for c in d.columns if c in (".geo", "system:index")]).describe().T.to_string())
        print(f"duplicate (hv001, hv002, hvidx): {d.duplicated(['hv001','hv002','hvidx']).sum()}")
        print(f"clusters: {d['hv001'].nunique()}  households: {d[['hv001','hv002']].drop_duplicates().shape[0]:,}")
        print("year x month rows:\n" + d.groupby(["year", "month"]).size().to_string())
        # which PR rows are these?
        j = d[["hv001", "hv002", "hvidx"]].merge(pr, on=["hv001", "hv002", "hvidx"], how="left", indicator=True)
        print("match to PR on (hv001, hv002, hvidx):\n" + j["_merge"].value_counts().to_string())
        for v in ("hml35", "hml32", "hc1", "hv105", "hv103"):
            if v in j:
                print(f"  among matched rows, {v} non-missing: {j[v].notna().sum():,}; range {j[v].min()} .. {j[v].max()}")
        # rows in PR with an RDT result that are not in this file
        pr_rdt = pr[pr["hml35"].notna()][["hv001", "hv002", "hvidx"]]
        k = pr_rdt.merge(d[["hv001", "hv002", "hvidx"]], how="left", indicator=True)["_merge"].value_counts()
        print("PR persons with an RDT result (hml35 non-missing), found in this file?\n" + k.to_string())
        dc = set(d["hv001"].unique())
        print(f"PR clusters absent from this file: {sorted(pr_cl - dc)}")
        if "hv008" in d:
            cmc_ok = (d["year"] == 1900 + (d["hv008"] - 1) // 12) & (d["month"] == (d["hv008"] - 1) % 12 + 1)
            print(f"year/month equal to the interview CMC hv008: {cmc_ok.sum():,} of {len(d):,}")
        # coordinates against GE
        g = d.merge(ge[["DHSCLUST", "LATNUM", "LONGNUM"]].assign(DHSCLUST=lambda x: x.DHSCLUST.astype(int)),
                    left_on="hv001", right_on="DHSCLUST", suffixes=("", "_ge"))
        same = ((g["LATNUM"] - g["LATNUM_ge"]).abs() < 1e-5) & ((g["LONGNUM"] - g["LONGNUM_ge"]).abs() < 1e-5)
        print(f"coordinates identical to UGGE7IFL for the cluster: {same.sum():,} of {len(g):,}")
        if "precip_lag2" in d:
            per = d.groupby(["hv001", "year", "month"])[["precip_lag2", "temp_lag2"]].nunique()
            print(f"cluster-month cells: {len(per)}; cells with >1 distinct precip value: {(per['precip_lag2'] > 1).sum()}, temp: {(per['temp_lag2'] > 1).sum()}")
            print(f"distinct precip_lag2 values: {d['precip_lag2'].nunique()}; distinct temp_lag2: {d['temp_lag2'].nunique()}")
            miss = d[d["precip_lag2"].isna()]
            zero_cl = set(ge.loc[zero, "DHSCLUST"].astype(int))
            print(f"rows missing env values: {len(miss)}; their clusters: {sorted(miss['hv001'].unique())}")
            print(f"  all of these in the (0,0) clusters? {set(miss['hv001']).issubset(zero_cl)};"
                  f"  rows in (0,0) clusters with env values present: {d[d['hv001'].isin(zero_cl) & d['precip_lag2'].notna()].shape[0]}")
            print(f"  missing rows that are refugee clusters 321-342: {miss['hv001'].between(321, 342).sum()}; MIS clusters 172/208: {miss['hv001'].isin([172, 208]).sum()}")

    # ---------------- Follow-up checks ----------------
    print("\n" + "=" * 90)
    print("Follow-up checks")
    print("=" * 90)
    d = pd.read_csv(ATT / "malaria_points_for_gee.csv")
    rdt = pr[pr["hml35"].notna()]
    left = rdt.merge(d[["hv001", "hv002", "hvidx"]], how="left", indicator=True)
    out7 = left[left["_merge"] == "left_only"]
    print("PR children with an RDT result but absent from the CSVs (hml33, hml32, hml35):")
    print(out7[["hv001", "hv002", "hvidx", "hml33", "hml32", "hml35"]].to_string(index=False))
    kids = pr[pr["hc1"].notna()]
    print(f"children with hc1 (age in months) present: {len(kids):,}; by hml33:")
    print(kids["hml33"].value_counts(dropna=False).to_string())
    print(f"children in CSV who were in refugee clusters (hv025 == 3): {pr.merge(d[['hv001','hv002','hvidx']])['hv025'].eq(3).sum()}")
    print(f"shdistrict carries value labels: {bool(pr_val.get(pr_ln.get('shdistrict', ''), {}))}; "
          f"number of labels: {len(pr_val.get(pr_ln.get('shdistrict', ''), {}))}")
    print(f"region polygons: valid geometries {rg.is_valid.sum()} of {len(rg)}; rows per Name:")
    print(rg["Name"].value_counts().to_string())
    b = rg[rg["Name"] == "Bukedi"]
    if len(b) == 2:
        print(f"  the two Bukedi geometries equal? {b.geometry.iloc[0].equals(b.geometry.iloc[1])}; "
              f"areas (deg^2): {b.geometry.area.round(5).tolist()}")
    gp = ge[~zero].copy()
    joined = gpd.sjoin(gp, rg[["Name", "geometry"]], how="left", predicate="within")
    joined = joined[~joined.index.duplicated()]
    print(f"GPS clusters (non-zero) falling inside some region polygon: {joined['Name'].notna().sum()} of {len(gp)}")
    mism = joined[joined["Name"].notna() & (joined["Name"].str.lower() != joined["DHSREGNA"].str.lower())]
    print(f"  of these, polygon name differs from the cluster's DHSREGNA: {len(mism)}")
    if len(mism):
        print(mism[["DHSCLUST", "DHSREGNA", "Name"]].to_string(index=False))


if __name__ == "__main__":
    buf = io.StringIO()
    with redirect_stdout(buf):
        main()
    text = buf.getvalue()
    (OUT / "describe.txt").write_text(text, encoding="utf-8")
    sys.stdout.write(text)
