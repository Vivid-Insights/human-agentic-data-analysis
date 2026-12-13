"""Step 4, sub-question 3, Appendix Figure A3: children infected over time in every region, under each scenario.

Run with:  cd Code && uv run python 20b_figA3_sq3_all_regions.py   (after 19_sq3_transmission_seis.py)

Reads   outputs/tables/sq3_seis_curves.csv, outputs/tables/sq3_seis_results.csv (order and observed prevalence)
Writes  outputs/figures/figA3_sq3_all_regions.png (and dark/)

One panel per region, ordered by observed prevalence as in Figures 6 and 7. Each panel has its own vertical scale,
because prevalence ranges from 0.2% to 34.4%. Spraying (90%), roofs (73.7% where below it) and both, over 36 months.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

import viz_style as vs

CODE = Path(__file__).resolve().parent
CURVES = CODE / "outputs" / "tables" / "sq3_seis_curves.csv"
RESULTS = CODE / "outputs" / "tables" / "sq3_seis_results.csv"
NAME = "figA3_sq3_all_regions"
HOUSEHOLD = 1                                    # the levers are household factors: second series colour
STYLE = {"irs90": ("Spraying 90%", "--"), "roof_national": ("Roofs to 73.7%", ":"), "combined": ("Both", "-")}
MONTH = 365.25 / 12


def draw(c, res, theme):
    th = vs.use(theme)
    order = res[res.index != "All regions"].sort_values("observed_pct", ascending=False).index
    fig, axes = plt.subplots(5, 3, figsize=(15, 17), sharex=True)
    for ax, rn in zip(axes.ravel(), order):
        ax.axhline(res.loc[rn, "observed_pct"], color=th.muted, lw=1.2)
        for sc, (lab, ls) in STYLE.items():
            g = c[(c.region == rn) & (c.scenario == sc) & (c.day <= 36 * MONTH + 1)]
            ax.plot(g["day"] / MONTH, 100 * g["children_I"], color=th.series[HOUSEHOLD], ls=ls, lw=2.2, label=lab)
        ax.set_title(rn, loc="left", fontsize=14, color=th.text_primary)
        ax.set_ylim(bottom=0)
        ax.set_xlim(0, 36)
        ax.set_xticks([0, 12, 24, 36])
    for ax in axes[-1]:
        ax.set_xlabel("Months")
    for ax in axes[:, 0]:
        ax.set_ylabel("Children infected (%)")
    h, l = axes[0, 0].get_legend_handles_labels()
    fig.legend(h + [plt.Line2D([0], [0], color=th.muted, lw=1.2)], l + ["Now"], loc="upper right", ncol=4,
               fontsize=13, bbox_to_anchor=(1.0, 0.985))
    vs.header(fig, "Children infected over time in each region, by scenario")
    vs.source_note(fig, "Model calibrated to each region's prevalence in the Uganda Malaria Indicator Survey 2018–19; "
                        "central parameter values. Each panel has its own vertical scale.")
    vs.layout(fig, top=0.95)
    vs.save(fig, NAME)


def main():
    c = pd.read_csv(CURVES)
    res = pd.read_csv(RESULTS).set_index("region")
    for theme in ("light", "dark"):
        draw(c, res, theme)


if __name__ == "__main__":
    main()
