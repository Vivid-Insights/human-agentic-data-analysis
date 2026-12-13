"""Step 4, sub-question 3, Figure 9: reproduction number by region and scenario, and the spraying needed for Rc < 1.

Run with:  cd Code && uv run python 21_fig9_sq3_reproduction.py   (after 19_sq3_transmission_seis.py)

Reads   outputs/tables/sq3_seis_results.csv     (Rc now and under each scenario, with 2.5-97.5% ranges)
        outputs/tables/sq3_seis_threshold.csv   (spraying coverage at which Rc = 1, roofs raised to 73.7% where below)
Writes  outputs/figures/fig9_sq3_reproduction.png (and dark/)

Left: Rc on a log scale, line at 1. Ranges drawn for now and for both levers; single levers as points.
Right: spraying coverage at which Rc = 1, at the calibrated R0 and at the published entomological R0 of 30 and 115
(Smith et al. 2007). At R0 = 815 no coverage of the two levers reaches Rc < 1; the caption says so.
Regions ordered by observed prevalence, highest at the top, as in Figures 6 and 7.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FixedLocator, NullLocator

import viz_style as vs

CODE = Path(__file__).resolve().parent
RESULTS = CODE / "outputs" / "tables" / "sq3_seis_results.csv"
THRESH = CODE / "outputs" / "tables" / "sq3_seis_threshold.csv"
NAME = "fig9_sq3_reproduction"
HOUSEHOLD = 1


def draw(res, thr, theme):
    th = vs.use(theme)
    res = res[res.region != "All regions"].sort_values("observed_pct").reset_index(drop=True)
    y = np.arange(len(res))
    c = th.series[HOUSEHOLD]
    fig, (a, b) = plt.subplots(1, 2, figsize=(15, 9.5), sharey=True, gridspec_kw={"width_ratios": [1.25, 1]})
    a.axvline(1, color=th.text_secondary, lw=1.3)
    a.hlines(y + 0.17, res["Rc_current_lo"], res["Rc_current_hi"], color=th.muted, lw=2, alpha=0.7)
    a.scatter(res["Rc_current"], y + 0.17, s=80, facecolor=th.surface, edgecolor=th.muted, lw=1.8, zorder=3, label="Now")
    a.scatter(res["Rc_irs90"], y, s=80, marker="^", color=c, alpha=0.75, zorder=3, label="Spraying 90%")
    a.scatter(res["Rc_roof_national"], y, s=70, marker="s", facecolor="none", edgecolor=c, lw=1.6, zorder=3,
              label="Roofs to 73.7%")
    a.hlines(y - 0.17, res["Rc_combined_lo"], res["Rc_combined_hi"], color=c, lw=2, alpha=0.6)
    a.scatter(res["Rc_combined"], y - 0.17, s=85, color=c, zorder=4, label="Both")
    a.set_xscale("log")
    a.set_xlim(0.08, 40)
    a.xaxis.set_major_locator(FixedLocator([0.1, 0.3, 1, 3, 10, 30]))
    a.xaxis.set_minor_locator(NullLocator())
    a.set_xticklabels(["0.1", "0.3", "1", "3", "10", "30"])
    a.set_xlabel("Reproduction number, $R_c$ (log scale)")
    a.set_title("$R_c$ now and in each scenario", loc="left", fontsize=14, color=th.text_primary)
    a.legend(loc="lower right", fontsize=12)
    a.set_yticks(y, res["region"], fontsize=13.5)
    a.grid(axis="y", visible=False)

    t = thr.pivot(index="region", columns="R0_basis", values="spray_needed_roofs_national").reindex(res["region"])
    pct = lambda s: 100 * s.replace(np.inf, np.nan)
    b.scatter(pct(t["calibrated"]), y, s=85, color=c, zorder=4, label="Calibrated $R_0$")
    b.scatter(pct(t["lit_q25"]), y, s=75, facecolor=th.surface, edgecolor=th.text_secondary, lw=1.6, zorder=3,
              label="$R_0$ = 30")
    b.scatter(pct(t["lit_median"]), y, s=75, marker="s", facecolor=th.surface, edgecolor=th.text_secondary, lw=1.6,
              zorder=3, label="$R_0$ = 115")
    b.axvline(90, color=th.muted, lw=1, ls=":")
    b.set_xlim(0, 104)
    b.set_xticks([0, 25, 50, 75, 90, 100])
    b.set_xlabel("Children in sprayed homes (%)")
    b.set_title("Spraying needed for $R_c$ < 1, roofs to 73.7%", loc="left", fontsize=14, color=th.text_primary)
    b.legend(loc="upper left", fontsize=12)
    b.grid(axis="y", visible=False)
    vs.header(fig, "Reproduction number by region, and the spraying needed to bring it below 1")
    vs.source_note(fig, "Model calibrated to each region's prevalence in the Uganda Malaria Indicator Survey 2018–19. "
                        "Bars: 2.5th–97.5th percentile of 2,000 parameter draws. Published $R_0$ values from Smith et al. "
                        "(2007). Dotted line: 90% spraying.")
    vs.layout(fig, top=0.92)
    vs.save(fig, NAME)


def main():
    res = pd.read_csv(RESULTS)
    thr = pd.read_csv(THRESH)
    for theme in ("light", "dark"):
        draw(res, thr, theme)


if __name__ == "__main__":
    main()
