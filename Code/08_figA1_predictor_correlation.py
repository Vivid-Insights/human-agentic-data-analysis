"""Step 3, sub-question 1, Figure A1 (appendix only): how strongly the 19 candidate factors move
together.

Run with:  cd Code && uv run python 08_figA1_predictor_correlation.py   (after 04_merge_env.py)

Reads   outputs/data/analysis.parquet
Writes  outputs/figures/figA1_predictor_correlation.png        (light)
        outputs/figures/dark/figA1_predictor_correlation.png   (dark)
        outputs/tables/figA1_predictor_correlation.csv          (the matrix plotted)

Spearman rank correlation between every pair of factors, over the 7,053 children, each pair
using the children with both values (pairwise). Rank correlation suits the mix of binary,
ordinal (wealth quintile) and continuous factors. The outcome is not included: the figure is
about the predictors only, and feeds the step 4 decision on factors that overlap.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

import viz_style as vs

CODE = Path(__file__).resolve().parent
DATA = CODE / "outputs" / "data" / "analysis.parquet"
TABLES = CODE / "outputs" / "tables"
NAME = "figA1_predictor_correlation"

FACTORS = {
    "hml16a": "Age (months)", "hv104": "Sex (female)", "hml19": "Treated net",
    "hv253": "IRS", "hv270": "Wealth quintile", "hv025": "Rural",
    "floor_finished": "Finished floor", "wall_finished": "Finished wall", "roof_finished": "Finished roof",
    "precip_lag1": "Rainfall, month before", "precip_lag2": "Rainfall, 2 months before",
    "soil_moisture": "Soil moisture",
    "temp_day_lag1": "Day temp., month before", "temp_day_lag2": "Day temp., 2 months before",
    "temp_night_lag1": "Night temp., month before", "temp_night_lag2": "Night temp., 2 months before",
    "ndvi_lag1": "NDVI", "evi_lag1": "EVI", "ALT_DEM": "Altitude",
}


def draw(r: pd.DataFrame, theme: str) -> None:
    th = vs.use(theme)
    # Diverging scale built from the palette: blue negative, surface at zero, orange positive
    cmap = LinearSegmentedColormap.from_list("div", [th.series[0], th.surface, th.series[1]])
    fig, ax = plt.subplots(figsize=(15, 13.5))
    im = ax.imshow(r.values, cmap=cmap, vmin=-1, vmax=1)
    labels = [FACTORS[c] for c in r.columns]
    ax.set_xticks(range(len(labels)), labels, rotation=55, ha="right", fontsize=12)
    ax.set_yticks(range(len(labels)), labels, fontsize=12)
    ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)
    for i in range(len(r)):
        for j in range(len(r)):
            v = r.values[i, j]
            txt = "0.00" if round(v, 2) == 0 else f"{v:.2f}".replace("-", "−")  # no "−0.00"
            ax.text(j, i, txt, ha="center", va="center", fontsize=8.6,
                    color=th.text_primary if abs(v) < 0.75 else th.surface)
    cb = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.02)
    cb.set_label("Spearman rank correlation", fontsize=13)
    cb.outline.set_visible(False)
    vs.header(fig, "How strongly the candidate factors move together")
    vs.source_note(fig, "Source: Uganda Malaria Indicator Survey 2018–19 (DHS Program); CHIRPS, MODIS, SMAP. "
                        "7,053 children; pairwise complete; unweighted.")
    vs.layout(fig, top=0.95)
    vs.save(fig, NAME)


def main() -> None:
    d = pd.read_parquet(DATA)[list(FACTORS)].astype("float64")
    d["hv104"] = (d["hv104"] == 2).astype(float)          # 1 = female
    d["hv025"] = (d["hv025"] == 2).astype(float)          # 1 = rural
    r = d.corr(method="spearman")
    TABLES.mkdir(parents=True, exist_ok=True)
    r.rename(index=FACTORS, columns=FACTORS).to_csv(TABLES / f"{NAME}.csv")
    pairs = (r.where(~pd.DataFrame([[i >= j for j in range(len(r))] for i in range(len(r))],
                                   index=r.index, columns=r.columns))
             .stack().rename("rho").reset_index())
    pairs["abs"] = pairs["rho"].abs()
    print("pairs with |rho| >= 0.5:")
    for _, p in pairs[pairs["abs"] >= 0.5].sort_values("abs", ascending=False).iterrows():
        print(f"  {FACTORS[p['level_0']]:<30} {FACTORS[p['level_1']]:<30} {p['rho']:+.2f}")
    for theme in ("light", "dark"):
        draw(r, theme)


if __name__ == "__main__":
    main()
