"""Step 1, merge 1 of the analysis dataset: tested children (PR) + household context (HR).

Run with:  cd Code && uv run python 02_merge_pr_hr.py

Reads   ../Attachments/UGPR7IFL.DTA, ../Attachments/UGHR7IFL.DTA (never modified)
Writes  outputs/data/01_pr_hr.parquet  - the merged dataset, DHS numeric codes kept
        outputs/data/01_pr_hr.csv      - the same, for inspection
        outputs/data/01_pr_hr_log.txt  - row counts at every stage

Choices (agreed with the user, recorded in Appendix.md > Data Summary):
- Outcome hml32 (microscopy). Rows kept: hml32 in {0 negative, 1 positive}. Rows with
  hml32 missing (not a tested child) or 6 "test undetermined" / 7 "sample not found" dropped.
- Net use: hml19 (slept under an ever-treated net) only; hml20 is identical in this survey.
- hv105 (age in years) not selected: it disagrees with hml16a (age in months) for some
  children, and hml16a is the age measure for the tested children.
- hv253 = 8 ("don't know") set to missing. Otherwise values are kept as DHS codes.
- Survey design: hv005 (weight) and hv022 (stratum). The PSU hv021 is identical to hv001
  in this survey, so hv001 serves as the PSU.
"""

from __future__ import annotations

import io
import sys
from contextlib import redirect_stdout
from pathlib import Path

import pandas as pd

CODE = Path(__file__).resolve().parent
ATT = CODE.parent / "Attachments"
OUT = CODE / "outputs" / "data"
OUT.mkdir(parents=True, exist_ok=True)

PR_COLS = ["hv001", "hv002", "hvidx", "hv005", "hv008", "hv022", "hv104", "hv024",
           "hv025", "hml32", "hml35", "hml16a", "hml19"]
HR_COLS = ["hv001", "hv002", "hv270", "hv213", "hv214", "hv215", "hv253"]
KEEP_HML32 = [0, 1]


def read(path: Path, cols: list[str]) -> pd.DataFrame:
    return pd.read_stata(path, columns=cols, convert_categoricals=False)


def main() -> None:
    pr = read(ATT / "UGPR7IFL.DTA", PR_COLS)
    print(f"PR rows read: {len(pr):,}")
    print("hml32 before filtering (code: count):", pr["hml32"].value_counts(dropna=False).sort_index().to_dict())

    kids = pr[pr["hml32"].isin(KEEP_HML32)].copy()
    print(f"dropped, hml32 missing (not tested / not a child): {pr['hml32'].isna().sum():,}")
    print(f"dropped, hml32 = 6 or 7 (undetermined / not found): {pr['hml32'].isin([6, 7]).sum():,}")
    print(f"children kept: {len(kids):,}")

    hr = read(ATT / "UGHR7IFL.DTA", HR_COLS)
    print(f"HR rows read: {len(hr):,}; duplicate household keys: {hr.duplicated(['hv001', 'hv002']).sum()}")

    merged = kids.merge(hr, on=["hv001", "hv002"], how="left", validate="many_to_one", indicator=True)
    print("merge result:", merged["_merge"].value_counts().to_dict())
    assert (merged["_merge"] == "both").all(), "a child has no matching household"
    assert len(merged) == len(kids), "merge changed the row count"
    merged = merged.drop(columns="_merge")

    # Cleaning: IRS "don't know" -> missing
    dk = merged["hv253"] == 8
    print(f"hv253 = 8 (don't know) set to missing: {dk.sum():,} children")
    merged["hv253"] = merged["hv253"].mask(dk)

    # Integer codes back to integers (Stata stores some as float because of missing values);
    # nullable Int64 where a column has missing values
    for c in merged.columns:
        s = merged[c].dropna()
        if (s % 1 == 0).all():
            merged[c] = merged[c].astype("int64" if merged[c].notna().all() else "Int64")

    print(f"\nmerged: {merged.shape[0]:,} rows x {merged.shape[1]} columns")
    print(f"households: {merged[['hv001','hv002']].drop_duplicates().shape[0]:,}; clusters: {merged['hv001'].nunique()}")
    print("missing values per column:\n" + merged.isna().sum().to_string())
    print("\nhml32 (outcome):", merged["hml32"].value_counts().sort_index().to_dict())
    print("hv253 (IRS) after cleaning:", merged["hv253"].value_counts(dropna=False).sort_index().to_dict())
    print(f"hml16a range {merged['hml16a'].min()}..{merged['hml16a'].max()}")

    merged.to_parquet(OUT / "01_pr_hr.parquet", index=False)
    merged.to_csv(OUT / "01_pr_hr.csv", index=False)


if __name__ == "__main__":
    buf = io.StringIO()
    with redirect_stdout(buf):
        main()
    (OUT / "01_pr_hr_log.txt").write_text(buf.getvalue(), encoding="utf-8")
    sys.stdout.write(buf.getvalue())
