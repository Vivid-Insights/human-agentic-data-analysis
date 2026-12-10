"""Step 1 check (contract rule: scan for missing-value codes before summarising anything).

Run with:  cd Code && uv run python 01c_scan_missing_codes.py   (after 04_merge_env.py)

Reads   outputs/data/analysis.parquet (the analysis dataset)
        ../Attachments/UGPR7IFL.DTA, ../Attachments/UGHR7IFL.DTA (for the value labels)
Writes  outputs/01_describe/missing_code_scan.txt

For every column of the analysis dataset:
  1. sentinel values: -9, -99, -999, -9999, 9999, 99999 anywhere, and in labelled DHS
     variables any code whose label reads like "don't know", "missing", "not applicable",
     "other" or "inconsistent";
  2. codes present in the data that have no value label (labelled variables);
  3. values outside the documented or physically possible range (unlabelled variables).
Counts are given overall and by region (hv024), the only unit level in this one-survey file.
Nothing is changed; the scan reports, and the decision on each finding is the user's.
"""

from __future__ import annotations

import io
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path

import pandas as pd

CODE = Path(__file__).resolve().parent
ATT = CODE.parent / "Attachments"
DATA = CODE / "outputs" / "data"
OUT = CODE / "outputs" / "01_describe"

SENTINELS = [-9, -99, -999, -9999, 9999, 99999]
SUSPECT_LABEL = re.compile(r"don.?t know|missing|not applicable|\bna\b|other|inconsistent|not dejure", re.I)

# Documented or physically possible ranges for unlabelled numeric columns (inclusive)
RANGES = {
    "hv001": (1, 342), "hv002": (1, 999), "hvidx": (1, 99),
    "hv005": (1, None), "hv008": (1428, 1429),      # CMC: Dec 2018, Jan 2019 (survey fieldwork in file)
    "hml16a": (0, 59),                              # age in months, children 0-59
    "LATNUM": (-1.5, 4.3), "LONGNUM": (29.5, 35.1), # Uganda bounding box, degrees
    "ALT_DEM": (0, 5200),                           # metres; Uganda's highest point is about 5,100 m
    "precip_lag1": (0, None), "precip_lag2": (0, None),          # mm, monthly total
    "temp_day_lag1": (-10, 70), "temp_day_lag2": (-10, 70),      # degrees C, land surface
    "temp_night_lag1": (-20, 50), "temp_night_lag2": (-20, 50),
    "ndvi_lag1": (-1, 1), "evi_lag1": (-1, 1),                   # vegetation indices
    "soil_moisture": (0, 0.9),                                   # m3/m3
}
DERIVED_01 = ["floor_finished", "wall_finished", "roof_finished"]


def labels() -> tuple[dict, dict]:
    """Value labels for each PR/HR column, keyed by column name."""
    out, varlab = {}, {}
    for f in ("UGPR7IFL.DTA", "UGHR7IFL.DTA"):
        with pd.io.stata.StataReader(ATT / f) as r:
            # Read the whole file: reading a column subset also truncates the label assignments
            df = r.read(convert_categoricals=False)
            vl = r.value_labels()
            for col, lbl in zip(df.columns, r._lbllist):  # every variable, with its label set
                if col not in out and lbl in vl:
                    out[col] = vl[lbl]
            for col, text in r.variable_labels().items():
                varlab.setdefault(col, text)
    return out, varlab


def main() -> None:
    a = pd.read_parquet(DATA / "analysis.parquet")
    vl, varlab = labels()
    print(f"analysis dataset: {len(a):,} rows x {a.shape[1]} columns\n")
    findings = 0

    for col in a.columns:
        s = a[col]
        if not pd.api.types.is_numeric_dtype(s):
            print(f"{col:<16} non-numeric ({s.dtype}); values: {sorted(s.dropna().unique().tolist())}")
            continue
        n_missing = int(s.isna().sum())
        msgs = []

        sent = s.isin(SENTINELS)
        if sent.any():
            msgs.append(f"sentinel values {s[sent].value_counts().to_dict()}")

        if col in vl:
            lab = vl[col]
            present = set(s.dropna().astype(int).unique())
            suspect = {c: lab[c] for c in present if c in lab and SUSPECT_LABEL.search(str(lab[c]))}
            if suspect:
                cnt = {c: int((s == c).sum()) for c in suspect}
                msgs.append(f"codes labelled as non-answers {suspect} counts {cnt}")
            unlabelled = sorted(c for c in present if c not in lab)
            if unlabelled and len(lab) >= 2:
                msgs.append(f"codes with no value label: {unlabelled[:15]}{' ...' if len(unlabelled) > 15 else ''}")
        elif col in RANGES:
            lo, hi = RANGES[col]
            bad = (s < lo if lo is not None else False) | (s > hi if hi is not None else False)
            bad = bad.fillna(False) if hasattr(bad, "fillna") else bad
            if bad.any():
                msgs.append(f"{int(bad.sum())} values outside [{lo}, {hi}]: min {s.min()}, max {s.max()}")
        elif col in DERIVED_01:
            bad = ~s.dropna().isin([0, 1])
            if bad.any():
                msgs.append(f"{int(bad.sum())} values other than 0/1")
        else:
            msgs.append("no label and no documented range recorded; range shown for inspection")

        rng = f"range {s.min()} .. {s.max()}" if s.notna().any() else "all missing"
        status = "; ".join(msgs) if msgs else "clean"
        if msgs and not msgs[0].startswith("no label"):
            findings += 1
        print(f"{col:<16} {rng:<28} missing {n_missing:>4}  {status}")
        if msgs and not msgs[0].startswith("no label") and "hv024" in a:
            flagged = sent if sent.any() else None
            if flagged is not None:
                print(f"{'':<16} by region hv024: {a.loc[flagged, 'hv024'].value_counts().sort_index().to_dict()}")

    print(f"\ncolumns with a finding: {findings}")
    print("\nlabel sets checked (code: label) for the coded predictors:")
    for col in ("hv104", "hml19", "hv253", "hv270", "hv025", "hml32", "hml35"):
        if col in vl:
            print(f"  {col:<6} {varlab.get(col, '')!r}: {vl[col]}")


if __name__ == "__main__":
    buf = io.StringIO()
    with redirect_stdout(buf):
        main()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "missing_code_scan.txt").write_text(buf.getvalue(), encoding="utf-8")
    sys.stdout.write(buf.getvalue())
