"""Sub-question 2, Figure 5: regions ranked by weighted malaria prevalence, with survey-design
95% confidence intervals.

Run with:  cd Code && uv run python 11_fig5_region_ranked.py   (after 14_sq2_regional_ci.py)

Reads   outputs/tables/sq2_regional_ci.csv  (estimates and intervals, exported by 14_sq2_regional_ci.py)
        outputs/tables/sq2_hypothesis2.csv   (national prevalence for the reference line)
Writes  outputs/figures/fig5_region_ranked.png        (light)
        outputs/figures/dark/fig5_region_ranked.png   (dark)

One dot per region at its weighted prevalence, with its 95% confidence interval as a bar,
regions ordered from highest to lowest, each labelled with its prevalence, interval, and the
children and clusters behind it. Drawn in step 3 without intervals; the intervals were added in
step 4 once the interval method was agreed. No estimate is recomputed here.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import pandas as pd

import viz_style as vs

CODE = Path(__file__).resolve().parent
TABLE = CODE / "outputs" / "tables" / "sq2_regional_ci.csv"
H2 = CODE / "outputs" / "tables" / "sq2_hypothesis2.csv"
NAME = "fig5_region_ranked"
OUTCOME = {"light": "#7b3294", "dark": "#c58fe0"}  # same outcome colour as Figure 4


def pc(v: float) -> str:
    """Interval limits: one decimal, or two below 1%, so a limit of 0.03% does not print as 0.0.
    Point estimates stay at one decimal everywhere, matching Figure 4 and the text."""
    return f"{v:.2f}" if v < 1 else f"{v:.1f}"


def draw(t: pd.DataFrame, national: float, n: int, clusters: int, theme: str) -> None:
    th = vs.use(theme)
    t = t.sort_values("pct").reset_index(drop=True)  # highest ends at the top
    fig, ax = plt.subplots(figsize=(13.5, 9.5))
    y = range(len(t))
    ax.hlines(y, t["ci_low"], t["ci_high"], color=OUTCOME[theme], lw=2.6, alpha=0.45, zorder=2)
    ax.scatter(t["pct"], y, s=130, color=OUTCOME[theme], zorder=3)
    ax.axvline(national, color=th.muted, lw=1.3, zorder=1)
    halo = [pe.withStroke(linewidth=3, foreground=th.surface)]
    for i, r in t.iterrows():
        ax.annotate(f"{r['pct']:.1f}% ({pc(r['ci_low'])}–{pc(r['ci_high'])})   "
                    f"{r['children']:,} children, {r['clusters']} clusters",
                    (r["ci_high"], i), textcoords="offset points", xytext=(10, 0), va="center",
                    fontsize=vs.ANNOT, color=th.text_secondary, path_effects=halo, zorder=4)
    ax.set_yticks(list(y), t["region"], fontsize=14)
    ax.set_xlim(0, 80)
    ax.set_xlabel("Children positive (%), weighted, with 95% confidence interval")
    ax.grid(axis="y", visible=False)
    ax.legend([plt.Line2D([0], [0], color=th.muted, lw=1.3)], [f"All regions ({national:.1f}%)"],
              loc="lower right", fontsize=13)
    vs.header(fig, "Regions ranked by malaria prevalence in children under five")
    vs.source_note(fig, f"Source: Uganda Malaria Indicator Survey 2018–19 (DHS Program), microscopy, {n:,} children "
                        f"in {clusters} located clusters, weighted; 95% CIs from the survey design (strata and clusters).")
    vs.layout(fig, top=0.94)
    vs.save(fig, NAME)


def main() -> None:
    t = pd.read_csv(TABLE)
    h = pd.read_csv(H2).iloc[0]
    print(f"national weighted prevalence: {h['national_pct']:.2f}%; widest interval reaches {t['ci_high'].max():.1f}%")
    for theme in ("light", "dark"):
        draw(t, float(h["national_pct"]), int(h["children"]), int(h["clusters_in_domain"]), theme)


if __name__ == "__main__":
    main()
