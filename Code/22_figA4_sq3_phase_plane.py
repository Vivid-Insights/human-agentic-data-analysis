"""Step 4, sub-question 3, Appendix Figure A4: phase plane for Karamoja under each scenario, with nullclines.

Run with:  cd Code && uv run python 22_figA4_sq3_phase_plane.py   (after 19b_sq3_nullclines.py)

Reads   outputs/tables/sq3_seis_nullclines.csv  (exported by 19b, checked there against the model run)
        outputs/tables/sq3_seis_curves.csv      (the simulated path, central parameters)
Writes  outputs/figures/figA4_sq3_phase_plane.png (and dark/)

Horizontal: children infected (%); vertical: mosquitoes infectious (%). In each panel the grey pair is today's
nullclines (crossing at today's level), the coloured pair the scenario's; the black line is the path the model takes
over 15 years. Where the coloured nullclines cross only at zero, Rc < 1 and transmission dies out.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import viz_style as vs

CODE = Path(__file__).resolve().parent
NULL = CODE / "outputs" / "tables" / "sq3_seis_nullclines.csv"
CURVES = CODE / "outputs" / "tables" / "sq3_seis_curves.csv"
NAME = "figA4_sq3_phase_plane"
REGION = "Karamoja"
CHILD = {"light": "#7b3294", "dark": "#c58fe0"}
MOSQ = {"light": "#8c6d1f", "dark": "#d4a72c"}
PANELS = [("irs90", "Spraying 90%"), ("roof_national", "Roofs to 73.7%"), ("combined", "Both")]


def nullclines(ax, g, child_col, mosq_col, ls_child="-", ls_mosq="--", lw=2.2, alpha=1.0):
    ax.plot(g["children_I_pct"], g["children_nullcline_mosq_I_pct"], color=child_col, ls=ls_child, lw=lw, alpha=alpha)
    ax.plot(g["children_I_pct"], g["mosq_nullcline_mosq_I_pct"], color=mosq_col, ls=ls_mosq, lw=lw, alpha=alpha)


def draw(nl, cv, theme):
    th = vs.use(theme)
    fig, axes = plt.subplots(1, 3, figsize=(15, 6.4), sharex=True, sharey=True)
    now = nl[(nl.region == REGION) & (nl.scenario == "current")]
    for ax, (sc, title) in zip(axes, PANELS):
        g = nl[(nl.region == REGION) & (nl.scenario == sc)]
        nullclines(ax, now, th.muted, th.muted, lw=1.6, alpha=0.9)
        nullclines(ax, g, CHILD[theme], MOSQ[theme])
        path = cv[(cv.region == REGION) & (cv.scenario == sc)]
        x, y = 100 * path["children_I"].to_numpy(), 100 * path["mosq_I"].to_numpy()
        ax.plot(x, y, color=th.text_primary, lw=1.6)
        for i in (3, 12, 30):
            ax.annotate("", xy=(x[i + 1], y[i + 1]), xytext=(x[i], y[i]),
                        arrowprops=dict(arrowstyle="-|>", color=th.text_primary, lw=1.4, mutation_scale=16))
        ax.scatter([x[0]], [y[0]], s=70, facecolor=th.surface, edgecolor=th.text_primary, lw=1.6, zorder=5)
        ax.scatter([x[-1]], [y[-1]], s=70, color=th.text_primary, zorder=5)
        ax.set_title(title, loc="left", fontsize=14, color=th.text_primary)
        ax.set_xlim(0, 40)
        ax.set_ylim(0, 32)
        ax.set_xlabel("Children infected (%)")
    axes[0].set_ylabel("Mosquitoes infectious (%)")
    handles = [plt.Line2D([0], [0], color=CHILD[theme], lw=2.2), plt.Line2D([0], [0], color=MOSQ[theme], lw=2.2, ls="--"),
               plt.Line2D([0], [0], color=th.muted, lw=1.6), plt.Line2D([0], [0], color=th.text_primary, lw=1.6)]
    labels = ["Children's nullcline", "Mosquitoes' nullcline", "Both nullclines now", "Path over 15 years"]
    fig.legend(handles, labels, loc="upper right", ncol=4, fontsize=12, bbox_to_anchor=(1.0, 0.955))
    vs.header(fig, f"{REGION}: how each scenario moves the nullclines and where the system settles")
    vs.source_note(fig, "Model calibrated to Karamoja's prevalence in the Uganda Malaria Indicator Survey 2018–19; "
                        "central parameter values. Open circle: today's level; filled circle: where the path ends.")
    vs.layout(fig, top=0.86)
    vs.save(fig, NAME)


def main():
    nl = pd.read_csv(NULL)
    cv = pd.read_csv(CURVES)
    for theme in ("light", "dark"):
        draw(nl, cv, theme)


if __name__ == "__main__":
    main()
