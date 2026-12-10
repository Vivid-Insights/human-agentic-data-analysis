"""Step 3, sub-question 2, Figure 4: regions ranked by weighted malaria prevalence.

Run with:  cd Code && uv run python 11_fig4_region_ranked.py   (after 09_regional_prevalence.py)

Reads   outputs/tables/regional_prevalence.csv
        outputs/data/analysis.parquet (for the national weighted prevalence only)
Writes  outputs/figures/fig4_region_ranked.png        (light)
        outputs/figures/dark/fig4_region_ranked.png   (dark)

One dot per region at its weighted prevalence, regions ordered from highest to lowest, each
labelled with its prevalence and the children and clusters behind it. No confidence interval
yet: the interval method (accounting for clusters and strata) is a step 4 decision, and the
intervals are added to this figure once it is agreed.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import pandas as pd

import viz_style as vs

CODE = Path(__file__).resolve().parent
TABLE = CODE / "outputs" / "tables" / "regional_prevalence.csv"
DATA = CODE / "outputs" / "data" / "analysis.parquet"
NAME = "fig4_region_ranked"
OUTCOME = {"light": "#7b3294", "dark": "#c58fe0"}  # same outcome colour as Figure 3


def draw(t: pd.DataFrame, national: float, theme: str) -> None:
    th = vs.use(theme)
    t = t.sort_values("pct_weighted").reset_index(drop=True)  # highest ends at the top
    fig, ax = plt.subplots(figsize=(13, 9.5))
    y = range(len(t))
    ax.hlines(y, 0, t["pct_weighted"], color=th.grid, lw=2, zorder=1)
    ax.scatter(t["pct_weighted"], y, s=130, color=OUTCOME[theme], zorder=3)
    ax.axvline(national, color=th.muted, lw=1.3, zorder=2)
    halo = [pe.withStroke(linewidth=3, foreground=th.surface)]
    for i, r in t.iterrows():
        ax.annotate(f"{r['pct_weighted']:.1f}%   ({r['children']:,} children, {r['clusters']} clusters)",
                    (r["pct_weighted"], i), textcoords="offset points", xytext=(12, 0), va="center",
                    fontsize=vs.ANNOT, color=th.text_secondary, path_effects=halo, zorder=4)
    ax.set_yticks(list(y), t["region"], fontsize=14)
    ax.set_xlim(0, 5 * (int(t["pct_weighted"].max() // 5) + 4))
    ax.set_xlabel("Children positive (%), weighted")
    ax.grid(axis="y", visible=False)
    ax.legend([plt.Line2D([0], [0], color=th.muted, lw=1.3)], [f"All regions ({national:.1f}%)"],
              loc="lower right", fontsize=13)
    vs.header(fig, "Regions ranked by malaria prevalence in children under five")
    vs.source_note(fig, "Source: Uganda Malaria Indicator Survey 2018–19 (DHS Program), microscopy, 7,053 children "
                        "in 316 located clusters, weighted.")
    vs.layout(fig, top=0.94)
    vs.save(fig, NAME)


def main() -> None:
    t = pd.read_csv(TABLE)
    d = pd.read_parquet(DATA, columns=["hv005", "hml32"])
    national = 100 * (d["hv005"] * d["hml32"]).sum() / d["hv005"].sum()
    print(f"national weighted prevalence: {national:.2f}%")
    for theme in ("light", "dark"):
        draw(t, national, theme)


if __name__ == "__main__":
    main()
