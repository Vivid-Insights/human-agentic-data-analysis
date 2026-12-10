"""Step 4, sub-question 1, Figure 3: forest plot of the adjusted odds ratios.

Run with:  cd Code && uv run python 13_fig3_sq1_forest.py   (after 12_sq1_logistic.py)

Reads   outputs/tables/sq1_coefficients.csv   (exported by 12_sq1_logistic.py; no refit here)
        outputs/tables/sq1_hypothesis1.csv    (n, positives and clusters for the source note)
Writes  outputs/figures/fig3_sq1_forest.png        (light)
        outputs/figures/dark/fig3_sq1_forest.png   (dark)

One row per term, in the model's order, coloured by factor group as in Figures 1 and 2
(child blue, household orange, environmental green). Point: adjusted odds ratio; bar: 95%
confidence interval; horizontal axis on a log scale with a reference line at 1. The aOR and
interval are printed at the right of each row, taken from the table.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FixedLocator, NullLocator

import viz_style as vs

CODE = Path(__file__).resolve().parent
COEF = CODE / "outputs" / "tables" / "sq1_coefficients.csv"
H1 = CODE / "outputs" / "tables" / "sq1_hypothesis1.csv"
NAME = "fig3_sq1_forest"
GROUP_COLOUR = {"child": 0, "household": 1, "environment": 2}  # same assignment as Figures 1 and 2
GROUP_LABEL = {"child": "Child factor", "household": "Household factor", "environment": "Environmental factor"}


def group(term: str) -> str:
    if term.startswith(("Age", "Female", "Slept")):
        return "child"
    if term.startswith(("IRS", "Wealth", "Rural", "Finished")):
        return "household"
    return "environment"


def label(term: str) -> str:
    return (term.replace(" (per SD)", ", per SD").replace("Rainfall, month before: quartile", "Rainfall, month before, Q")
                .replace("Rainfall, two months before: quartile", "Rainfall, two months before, Q"))


def fmt(v: float) -> str:
    return f"{v:.2f}"


def draw(t: pd.DataFrame, n: int, pos: int, clusters: int, theme: str) -> None:
    th = vs.use(theme)
    fig, ax = plt.subplots(figsize=(13, 14))
    y = np.arange(len(t))[::-1]
    for (_, r), yi in zip(t.iterrows(), y):
        c = th.series[GROUP_COLOUR[r["group"]]]
        ax.plot([r["ci_low"], r["ci_high"]], [yi, yi], color=c, lw=2.4, solid_capstyle="round", zorder=2)
        ax.scatter([r["aOR"]], [yi], s=70, color=c, zorder=3)
        ax.text(1.02, yi, f"{fmt(r['aOR'])} ({fmt(r['ci_low'])}–{fmt(r['ci_high'])})", transform=ax.get_yaxis_transform(),
                va="center", ha="left", fontsize=11.5, color=th.text_secondary)
    ax.axvline(1, color=th.text_secondary, lw=1.2, zorder=1)
    ax.set_xscale("log")
    ticks = [0.05, 0.1, 0.2, 0.5, 1, 2, 5]
    ax.xaxis.set_major_locator(FixedLocator(ticks))
    ax.xaxis.set_minor_locator(NullLocator())
    ax.set_xticklabels([str(v) for v in ticks])
    ax.set_xlim(0.03, 8)
    ax.set_yticks(y, [label(s) for s in t["term"]], fontsize=12.5)
    ax.set_ylim(-0.8, len(t) - 0.2)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Adjusted odds ratio (log scale)")
    handles = [plt.Line2D([0], [0], color=th.series[GROUP_COLOUR[g]], lw=2.4, marker="o", ms=7) for g in GROUP_LABEL]
    ax.legend(handles, list(GROUP_LABEL.values()), loc="lower left", fontsize=12.5)
    vs.header(fig, "Adjusted odds ratios of malaria infection")
    vs.source_note(fig, f"Source: Uganda Malaria Indicator Survey 2018–19 (DHS Program); CHIRPS, MODIS, SMAP. "
                        f"Logistic regression, {n:,} children ({pos} positive); 95% CIs with standard errors clustered on "
                        f"{clusters} survey clusters; unweighted.")
    vs.layout(fig, top=0.955)
    fig.subplots_adjust(right=0.80)
    vs.save(fig, NAME)


def main() -> None:
    t = pd.read_csv(COEF)
    t["group"] = t["term"].map(group)
    h = pd.read_csv(H1).iloc[0]
    print(f"terms plotted: {len(t)}; by group {t['group'].value_counts().to_dict()}")
    print(f"aOR range {t['aOR'].min():.3f}–{t['aOR'].max():.3f}; CI range {t['ci_low'].min():.3f}–{t['ci_high'].max():.3f}")
    for theme in ("light", "dark"):
        draw(t, int(h["n"]), int(h["positive"]), int(h["clusters"]), theme)


if __name__ == "__main__":
    main()
