"""Step 1, merge 3 of the analysis dataset: add the Earth Engine environmental columns and
flag the children without a location. Produces the analysis dataset.

Run with:  cd Code && uv run python 04_merge_env.py   (after 03_merge_gps.py)

Reads   outputs/data/02_pr_hr_ge.parquet
        ../Attachments/Uganda_Malaria_Env_Full-new.csv  (nine-column export; never modified)
Writes  outputs/data/analysis.parquet  - the analysis dataset
        outputs/data/analysis.csv      - the same, for inspection
        outputs/data/analysis_log.txt  - row counts and missing values

Choices (agreed with the user, recorded in Appendix.md > Data Summary):
- All nine environmental columns, joined one-to-one on hv001, hv002, hvidx.
- All 7,780 children kept. has_location = 1 if the cluster has coordinates (and so
  environmental values), 0 for the 727 children in clusters DHS withheld (refugee
  settlements) or could not verify. Analyses that need environmental values use
  has_location == 1. (Supersedes an earlier version that dropped the 727.)
- Altitude: ALT_DEM only. ALT_GPS is not carried into the analysis dataset.
"""

from __future__ import annotations

import io
import sys
from contextlib import redirect_stdout
from pathlib import Path

import pandas as pd

CODE = Path(__file__).resolve().parent
ATT = CODE.parent / "Attachments"
DATA = CODE / "outputs" / "data"

KEY = ["hv001", "hv002", "hvidx"]
ENV = ["precip_lag1", "precip_lag2", "temp_day_lag1", "temp_night_lag1", "temp_day_lag2",
       "temp_night_lag2", "ndvi_lag1", "evi_lag1", "soil_moisture"]


def missing(df: pd.DataFrame) -> str:
    na = df.isna().sum()
    return na[na > 0].to_string() if (na > 0).any() else "  none"


def main() -> None:
    d = pd.read_parquet(DATA / "02_pr_hr_ge.parquet")
    print(f"merge 2 rows read: {len(d):,}")

    env = pd.read_csv(ATT / "Uganda_Malaria_Env_Full-new.csv", usecols=KEY + ENV)
    print(f"environmental rows read: {len(env):,}; duplicate keys: {env.duplicated(KEY).sum()}")

    m = d.merge(env, on=KEY, how="left", validate="one_to_one", indicator=True)
    print("merge result:", m["_merge"].value_counts().to_dict())
    assert (m["_merge"] == "both").all(), "a child has no environmental row"
    assert len(m) == len(d), "merge changed the row count"
    m = m.drop(columns=["_merge", "ALT_GPS"])

    no_loc = m["LATNUM"].isna()
    no_env = m[ENV].isna().any(axis=1)
    assert (no_loc == no_env).all(), "children without coordinates differ from those without environmental values"
    m["has_location"] = (~no_loc).astype("int64")
    print(f"\nhas_location: 1 = {m['has_location'].sum():,}; 0 = {(m['has_location'] == 0).sum():,} "
          f"(by SOURCE {m.loc[no_loc, 'SOURCE'].value_counts().to_dict()}; "
          f"{m.loc[no_loc, 'hv001'].nunique()} clusters)")

    print(f"\nanalysis dataset: {m.shape[0]:,} rows x {m.shape[1]} columns; "
          f"{m[['hv001','hv002']].drop_duplicates().shape[0]:,} households; {m['hv001'].nunique()} clusters")
    print("hml32 (outcome):", m["hml32"].value_counts().sort_index().to_dict())
    print("\nmissing values, all 7,780 children:\n" + missing(m))
    sub = m[m["has_location"] == 1]
    print(f"\nmissing values, the {len(sub):,} children with has_location == 1:\n" + missing(sub))

    m.to_parquet(DATA / "analysis.parquet", index=False)
    m.to_csv(DATA / "analysis.csv", index=False)


if __name__ == "__main__":
    buf = io.StringIO()
    with redirect_stdout(buf):
        main()
    (DATA / "analysis_log.txt").write_text(buf.getvalue(), encoding="utf-8")
    sys.stdout.write(buf.getvalue())
