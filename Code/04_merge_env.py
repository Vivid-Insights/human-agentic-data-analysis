"""Step 1, merge 3 of the analysis dataset: add the Earth Engine environmental columns and
drop the children without a location. Produces the analysis dataset.

Run with:  cd Code && uv run python 04_merge_env.py   (after 03_merge_gps.py)

Reads   outputs/data/02_pr_hr_ge.parquet
        ../Attachments/Uganda_Malaria_Env_Full-new.csv  (nine-column export; never modified)
Writes  outputs/data/analysis.parquet  - the analysis dataset
        outputs/data/analysis.csv      - the same, for inspection
        outputs/data/analysis_log.txt  - row counts and missing values

Choices (agreed with the user, recorded in Appendix.md > Data Summary):
- All nine environmental columns, joined one-to-one on hv001, hv002, hvidx.
- Children in clusters without coordinates are dropped: those DHS withheld (refugee
  settlements, SOURCE = WTH) and those it could not verify (SOURCE = MIS). They are exactly
  the children without environmental values, so every analysis uses one sample.
  (History: first dropped; then kept with a has_location flag; dropped again 2026-12-07.)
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
    dropped = m[no_loc]
    print(f"\ndropped (no location): {len(dropped):,} children, "
          f"{dropped[['hv001','hv002']].drop_duplicates().shape[0]:,} households, {dropped['hv001'].nunique()} clusters; "
          f"by SOURCE {dropped['SOURCE'].value_counts().to_dict()}; "
          f"by hv025 (1 urban, 2 rural, 3 refugee) {dropped['hv025'].value_counts().sort_index().to_dict()}")
    print("dropped children by region hv024:", dropped["hv024"].value_counts().sort_index().to_dict())

    a = m[~no_loc].reset_index(drop=True)
    print(f"\nanalysis dataset: {a.shape[0]:,} rows x {a.shape[1]} columns; "
          f"{a[['hv001','hv002']].drop_duplicates().shape[0]:,} households; {a['hv001'].nunique()} clusters")
    print("hv025 (1 urban, 2 rural):", a["hv025"].value_counts().sort_index().to_dict())
    print(f"strata hv022 present: {a['hv022'].nunique()}")
    print("hml32 (outcome):", a["hml32"].value_counts().sort_index().to_dict())
    print("\nmissing values:\n" + missing(a))

    a.to_parquet(DATA / "analysis.parquet", index=False)
    a.to_csv(DATA / "analysis.csv", index=False)


if __name__ == "__main__":
    buf = io.StringIO()
    with redirect_stdout(buf):
        main()
    (DATA / "analysis_log.txt").write_text(buf.getvalue(), encoding="utf-8")
    sys.stdout.write(buf.getvalue())
