"""Step 1, merge 2 of the analysis dataset: add cluster GPS (UGGE7IFL) to merge 1.

Run with:  cd Code && uv run python 03_merge_gps.py   (after 02_merge_pr_hr.py)

Reads   outputs/data/01_pr_hr.parquet, ../Attachments/UGGE7IFL/UGGE7IFL.shp (never modified)
Writes  outputs/data/02_pr_hr_ge.parquet  - merge 1 + GPS columns
        outputs/data/02_pr_hr_ge.csv      - the same, for inspection
        outputs/data/02_pr_hr_ge_log.txt  - row counts and cleaning counts

Choices (agreed with the user, recorded in Appendix.md > Data Summary):
- Join hv001 = DHSCLUST, left join, one GPS row per cluster.
- Columns brought in: LATNUM, LONGNUM, ALT_GPS, ALT_DEM, SOURCE.
- LATNUM/LONGNUM of clusters at (0, 0) (SOURCE WTH or MIS) set to missing: (0, 0) is DHS's
  placeholder for "no location", not a location.
- ALT_GPS / ALT_DEM = 9999 (DHS's missing code) set to missing.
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
DATA = CODE / "outputs" / "data"

GE_COLS = ["LATNUM", "LONGNUM", "ALT_GPS", "ALT_DEM", "SOURCE"]


def main() -> None:
    d = pd.read_parquet(DATA / "01_pr_hr.parquet")
    print(f"merge 1 rows read: {len(d):,}")

    ge = gpd.read_file(ATT / "UGGE7IFL" / "UGGE7IFL.shp")
    ge = pd.DataFrame(ge.drop(columns="geometry"))
    ge["hv001"] = ge["DHSCLUST"].astype("int64")
    ge = ge[["hv001"] + GE_COLS]
    print(f"GPS clusters read: {len(ge)}; duplicate cluster ids: {ge['hv001'].duplicated().sum()}")

    # Cleaning, at cluster level
    zero = (ge["LATNUM"] == 0) & (ge["LONGNUM"] == 0)
    print(f"clusters at (0, 0) -> coordinates set to missing: {zero.sum()} "
          f"(SOURCE: {ge.loc[zero, 'SOURCE'].value_counts().to_dict()})")
    ge.loc[zero, ["LATNUM", "LONGNUM"]] = pd.NA
    for alt in ("ALT_GPS", "ALT_DEM"):
        bad = ge[alt] == 9999
        print(f"{alt} = 9999 -> missing: {bad.sum()} clusters")
        ge[alt] = ge[alt].mask(bad)

    m = d.merge(ge, on="hv001", how="left", validate="many_to_one", indicator=True)
    print("merge result:", m["_merge"].value_counts().to_dict())
    assert (m["_merge"] == "both").all(), "a child's cluster is not in the GPS file"
    assert len(m) == len(d), "merge changed the row count"
    m = m.drop(columns="_merge")

    print(f"\nmerged: {m.shape[0]:,} rows x {m.shape[1]} columns")
    print("children by SOURCE:", m["SOURCE"].value_counts().to_dict())
    print(f"children with no coordinates: {m['LATNUM'].isna().sum():,} "
          f"(refugee clusters 321-342: {m.loc[m['LATNUM'].isna(), 'hv001'].between(321, 342).sum():,}; "
          f"clusters 172/208: {m.loc[m['LATNUM'].isna(), 'hv001'].isin([172, 208]).sum():,})")
    print("missing values per column:\n" + m.isna().sum().to_string())
    for c in ("LATNUM", "LONGNUM", "ALT_GPS", "ALT_DEM"):
        print(f"{c} range {m[c].min()} .. {m[c].max()}")

    m.to_parquet(DATA / "02_pr_hr_ge.parquet", index=False)
    m.to_csv(DATA / "02_pr_hr_ge.csv", index=False)


if __name__ == "__main__":
    buf = io.StringIO()
    with redirect_stdout(buf):
        main()
    (DATA / "02_pr_hr_ge_log.txt").write_text(buf.getvalue(), encoding="utf-8")
    sys.stdout.write(buf.getvalue())
