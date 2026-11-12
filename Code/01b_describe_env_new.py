"""Step 1, describing pass for the nine-column Earth Engine export.

Run with:  cd Code && uv run python 01b_describe_env_new.py

Reads   ../Attachments/Uganda_Malaria_Env_Full-new.csv  (nine-column export, active GEE script)
        ../Attachments/Uganda_Malaria_Env_Full.csv      (older two-column export, for comparison)
        ../Attachments/malaria_points_for_gee.csv       (the points that were uploaded to GEE)
        ../Attachments/UGGE7IFL/UGGE7IFL.shp            (to identify the (0, 0) clusters)
Writes  outputs/01_describe/describe_env_new.txt

Describes columns, ranges, completeness and which rows are missing. The one comparison
made (old two-month rainfall vs new monthly totals) checks that the two exports are what
their code says they are; it relates no environmental variable to any outcome.
"""

from __future__ import annotations

import calendar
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

ENV = ["precip_lag1", "precip_lag2", "temp_day_lag1", "temp_night_lag1", "temp_day_lag2",
       "temp_night_lag2", "ndvi_lag1", "evi_lag1", "soil_moisture"]
KEY = ["hv001", "hv002", "hvidx"]


def main() -> None:
    new = pd.read_csv(ATT / "Uganda_Malaria_Env_Full-new.csv", dtype={"system:index": str})
    print(f"shape: {new.shape[0]:,} rows x {new.shape[1]} columns")
    print("columns:", list(new.columns))
    print(f"duplicate keys: {new.duplicated(KEY).sum()}")

    pts = pd.read_csv(ATT / "malaria_points_for_gee.csv")
    j = pts.merge(new, on=KEY, how="outer", suffixes=("", "_new"), indicator=True)
    print("rows vs malaria_points_for_gee.csv:", j["_merge"].value_counts().to_dict())
    for c in ("LATNUM", "LONGNUM", "hv008", "year", "month"):
        print(f"  {c} identical to the uploaded points: {((j[c] - j[c + '_new']).abs() < 1e-6).sum():,} of {len(j):,}")

    print("\nenvironmental columns: present, min, median, max")
    print(new[ENV].describe(percentiles=[0.5]).T[["count", "min", "50%", "max"]].to_string())

    ge = gpd.read_file(ATT / "UGGE7IFL" / "UGGE7IFL.shp")
    zero_cl = set(ge.loc[(ge.LATNUM == 0) & (ge.LONGNUM == 0), "DHSCLUST"].astype(int))
    in_zero = new["hv001"].isin(zero_cl)
    print(f"\nrows in the 24 clusters at (0, 0): {in_zero.sum()}")
    for c in ENV:
        miss = new[c].isna()
        print(f"  {c:<16} missing {miss.sum():>4}; of which in (0,0) clusters {(miss & in_zero).sum():>4}; "
              f"missing elsewhere {(miss & ~in_zero).sum():>3}; present in (0,0) clusters {(~miss & in_zero).sum()}")
    other = new[new[ENV].isna().any(axis=1) & ~in_zero]
    if len(other):
        print("rows with a missing value outside the (0,0) clusters, by cluster and column:")
        print(other.groupby("hv001")[ENV].apply(lambda g: g.isna().sum()).loc[lambda x: x.sum(axis=1) > 0].to_string())

    cells = new.groupby(["hv001", "year", "month"])[ENV].nunique()
    print(f"\ncluster-month cells: {len(cells)}; cells where any column takes >1 value: {(cells > 1).any(axis=1).sum()}")

    # Construction check: old precip_lag2 = mean daily rainfall over the two months before the
    # interview month (point). New precip_lag1 + precip_lag2 = total over the same two months
    # (2 km buffer). So old x days-in-window should be close to new lag1 + lag2.
    if not (ATT / "Uganda_Malaria_Env_Full.csv").exists():
        print("\nrainfall construction check skipped: the old two-column export has been removed "
              "(result as run on 2026-11-12 is recorded in Appendix.md)")
        return
    old = pd.read_csv(ATT / "Uganda_Malaria_Env_Full.csv")
    c = new.merge(old[KEY + ["precip_lag2"]].rename(columns={"precip_lag2": "old_mean"}), on=KEY)
    def days(row):
        y, m = int(row.year), int(row.month)
        tot = 0
        for k in (1, 2):
            mm, yy = m - k, y
            if mm <= 0:
                mm, yy = mm + 12, y - 1
            tot += calendar.monthrange(yy, mm)[1]
        return tot
    c["days"] = c.apply(days, axis=1)
    c["old_total"] = c["old_mean"] * c["days"]
    c["new_total"] = c["precip_lag1"] + c["precip_lag2"]
    cl = c.dropna(subset=["old_total", "new_total"]).drop_duplicates(["hv001", "year", "month"])
    ratio = cl["new_total"] / cl["old_total"]
    print(f"\nrainfall construction check over {len(cl)} cluster-months: new (lag1 + lag2) / old (mean x days)")
    print(f"  median {ratio.median():.3f}; 5th pct {ratio.quantile(0.05):.3f}; 95th pct {ratio.quantile(0.95):.3f}")
    print(f"  days in window: {sorted(c['days'].unique())}")


if __name__ == "__main__":
    buf = io.StringIO()
    with redirect_stdout(buf):
        main()
    (OUT / "describe_env_new.txt").write_text(buf.getvalue(), encoding="utf-8")
    sys.stdout.write(buf.getvalue())
