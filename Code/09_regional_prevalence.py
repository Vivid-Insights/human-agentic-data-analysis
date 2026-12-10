"""Step 3, sub-question 2: weighted malaria prevalence by region, the numbers behind
Figures 4 and 5.

Run with:  cd Code && uv run python 09_regional_prevalence.py   (after 04_merge_env.py)

Reads   outputs/data/analysis.parquet
Writes  outputs/tables/regional_prevalence.csv
        outputs/tables/regional_prevalence_log.txt

Prevalence per region = sum(weight x positive) / sum(weight), weight = hv005 / 1,000,000,
over the 7,053 children in located clusters. Estimating it on this subset or as a
subpopulation within the full design gives the same point estimate; the two differ only in
the standard error, which is a step 4 decision, so no interval is computed here.
The unweighted share is kept alongside for reference.
"""

from __future__ import annotations

import io
import sys
from contextlib import redirect_stdout
from pathlib import Path

import pandas as pd

CODE = Path(__file__).resolve().parent
DATA = CODE / "outputs" / "data" / "analysis.parquet"
TABLES = CODE / "outputs" / "tables"

# DHS region codes (hv024) and the names used in the report
REGIONS = {1: "Kampala", 2: "South Buganda", 3: "North Buganda", 4: "Busoga", 5: "Bukedi", 6: "Bugisu",
           7: "Teso", 8: "Karamoja", 9: "Lango", 10: "Acholi", 11: "West Nile", 12: "Bunyoro",
           13: "Tooro", 14: "Ankole", 15: "Kigezi"}


def main() -> None:
    d = pd.read_parquet(DATA)
    d["w"] = d["hv005"] / 1_000_000
    d["wy"] = d["w"] * d["hml32"]
    g = d.groupby("hv024")
    t = pd.DataFrame({
        "children": g.size(),
        "clusters": g["hv001"].nunique(),
        "positive": g["hml32"].sum(),
        "pct_unweighted": 100 * g["hml32"].mean(),
        "pct_weighted": 100 * g["wy"].sum() / g["w"].sum(),
    }).reset_index()
    t.insert(1, "region", t["hv024"].map(REGIONS))
    assert t["region"].notna().all() and len(t) == 15, "unexpected region codes"
    t = t.sort_values("pct_weighted", ascending=False).reset_index(drop=True)
    national = 100 * d["wy"].sum() / d["w"].sum()
    TABLES.mkdir(parents=True, exist_ok=True)
    t.to_csv(TABLES / "regional_prevalence.csv", index=False)
    print(t.round(2).to_string(index=False))
    print(f"\nall regions: {len(d):,} children, {d['hv001'].nunique()} clusters; "
          f"weighted prevalence {national:.2f}%, unweighted {100 * d['hml32'].mean():.2f}%")
    print(f"weighted prevalence range across regions: {t['pct_weighted'].min():.2f}% to {t['pct_weighted'].max():.2f}%")


if __name__ == "__main__":
    buf = io.StringIO()
    with redirect_stdout(buf):
        main()
    (TABLES / "regional_prevalence_log.txt").write_text(buf.getvalue(), encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stdout.write(buf.getvalue())
