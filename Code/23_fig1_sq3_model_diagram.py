"""Step 4, sub-question 3, Figure 1: compartment diagram of the transmission model, for Methods (requested by the user).

Run with:  cd Code && uv run python 23_fig1_sq3_model_diagram.py

Reads   nothing (a schematic of the model in 19_sq3_transmission_seis.py; no numbers from the data)
Writes  outputs/figures/fig1_sq3_model_diagram.png (and dark/)

Children across the top, left to right: S -> E -> I, and back to S (no lasting immunity). Mosquitoes across the
bottom, right to left: born into S_v, then E_v, then I_v, with deaths out of each. Laid out so that infectious
mosquitoes sit under the children's infection arrow and infected children over the mosquitoes' infection arrow, so
the two links between the populations are short vertical arrows that do not cross. The levers act on both links.
Colours as elsewhere: children in the outcome colour, mosquitoes in their own, levers in the household colour.
"""

from __future__ import annotations

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

import viz_style as vs

NAME = "fig1_sq3_model_diagram"
CHILD = {"light": "#7b3294", "dark": "#c58fe0"}
MOSQ = {"light": "#8c6d1f", "dark": "#d4a72c"}
HOUSEHOLD = 1
W, H = 1.9, 1.1
Y_CHILD, Y_MOSQ = 5.3, 1.2
CHILD_X = [1.0, 4.6, 8.2]           # S, E, I (left edges)
MOSQ_X = [10.0, 6.4, 2.8]           # S_v, E_v, I_v (left edges), right to left


def box(ax, x, y, title, sub, colour, th):
    ax.add_patch(FancyBboxPatch((x, y), W, H, boxstyle="round,pad=0.02,rounding_size=0.12", linewidth=2.2,
                                edgecolor=colour, facecolor=th.surface, zorder=3))
    ax.text(x + W / 2, y + H * 0.64, title, ha="center", va="center", fontsize=24, color=colour, zorder=4)
    ax.text(x + W / 2, y + H * 0.24, sub, ha="center", va="center", fontsize=12, color=th.text_secondary, zorder=4)


def arrow(ax, p, q, colour, ls="-", rad=0.0, lw=2.0):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=20, color=colour, lw=lw, linestyle=ls,
                                 connectionstyle=f"arc3,rad={rad}", zorder=2, shrinkA=1, shrinkB=1))


def label(ax, x, y, text, th, ha="center", colour=None, size=13):
    ax.text(x, y, text, ha=ha, va="center", fontsize=size, color=colour or th.text_secondary, zorder=5,
            path_effects=[pe.withStroke(linewidth=4, foreground=th.surface)])


def draw(theme):
    th = vs.use(theme)
    c, m, lev = CHILD[theme], MOSQ[theme], th.series[HOUSEHOLD]
    fig, ax = plt.subplots(figsize=(14, 8.6))
    ax.set_xlim(-0.2, 12.9)
    ax.set_ylim(0.0, 8.3)
    ax.axis("off")
    label(ax, 0.05, Y_CHILD + H / 2, "Children", th, ha="left", colour=c, size=15)
    label(ax, 0.05, Y_MOSQ + H / 2, "Mosquitoes", th, ha="left", colour=m, size=15)

    # children, left to right
    for x, t, s in zip(CHILD_X, ["$S$", "$E$", "$I$"], ["uninfected", "not yet detectable", "infected"]):
        box(ax, x, Y_CHILD, t, s, c, th)
    yc = Y_CHILD + H / 2
    s_to_e = ((CHILD_X[0] + W + CHILD_X[1]) / 2)
    arrow(ax, (CHILD_X[0] + W, yc), (CHILD_X[1], yc), c)
    label(ax, s_to_e, yc + 0.32, r"infection, $\lambda$", th)
    arrow(ax, (CHILD_X[1] + W, yc), (CHILD_X[2], yc), c)
    label(ax, (CHILD_X[1] + W + CHILD_X[2]) / 2, yc + 0.45, "detectable after\n~10 days, " + r"$\sigma_h$", th)
    arrow(ax, (CHILD_X[2] + W / 2, Y_CHILD + H), (CHILD_X[0] + W / 2, Y_CHILD + H), c, rad=0.3)
    label(ax, (CHILD_X[0] + CHILD_X[2] + W) / 2, Y_CHILD + H + 1.42, r"recovery, $\rho(\lambda)$: no lasting immunity", th)

    # mosquitoes, right to left
    for x, t, s in zip(MOSQ_X, ["$S_v$", "$E_v$", "$I_v$"], ["uninfected", "not yet infectious", "infectious"]):
        box(ax, x, Y_MOSQ, t, s, m, th)
    ym = Y_MOSQ + H / 2
    sv_to_ev = (MOSQ_X[1] + W + MOSQ_X[0]) / 2
    arrow(ax, (MOSQ_X[0], ym), (MOSQ_X[1] + W, ym), m)
    label(ax, sv_to_ev, ym - 0.34, r"infection, $acX$", th)
    arrow(ax, (MOSQ_X[1], ym), (MOSQ_X[2] + W, ym), m)
    label(ax, (MOSQ_X[2] + W + MOSQ_X[1]) / 2, ym - 0.45, "parasite develops\n~10 days, " + r"$\sigma_v$", th)
    arrow(ax, (MOSQ_X[0] + W + 0.85, ym), (MOSQ_X[0] + W, ym), m)
    label(ax, MOSQ_X[0] + W + 0.45, ym + 0.32, "birth, $g$", th)
    for x in MOSQ_X:
        arrow(ax, (x + W / 2, Y_MOSQ), (x + W / 2, Y_MOSQ - 0.75), m)
    label(ax, MOSQ_X[2] + W / 2 - 0.12, Y_MOSQ - 0.5, "death, $g$", th, ha="right")

    # links: infectious mosquitoes -> children's infection; infected children -> mosquitoes' infection
    x1 = MOSQ_X[2] + W / 2
    assert abs(x1 - s_to_e) < 1e-9
    x2 = CHILD_X[2] + W / 2
    assert abs(x2 - sv_to_ev) < 1e-9
    arrow(ax, (x1, Y_MOSQ + H), (x1, yc - 0.06), th.text_primary, ls=(0, (5, 4)), lw=1.7)
    arrow(ax, (x2, Y_CHILD), (x2, ym + 0.06), th.text_primary, ls=(0, (5, 4)), lw=1.7)
    label(ax, x1 - 0.18, 4.05, "infectious bites\ninfect children", th, ha="right")
    label(ax, x2 + 0.18, 4.05, "bites on infected\nchildren infect\nmosquitoes", th, ha="left")

    # levers, joined to both links
    lx, ly, lw_, lh = (x1 + x2) / 2, 3.35, 3.4, 0.9
    ax.add_patch(FancyBboxPatch((lx - lw_ / 2, ly - lh / 2), lw_, lh, boxstyle="round,pad=0.02,rounding_size=0.1",
                                linewidth=1.8, edgecolor=lev, facecolor=th.surface, zorder=3))
    label(ax, lx, ly, "Spraying and finished roofs\ncut bites on both links (" + r"$\varepsilon$" + ")", th,
          colour=lev, size=13.5)
    for xe, xl in ((x1, lx - lw_ / 2), (x2, lx + lw_ / 2)):
        ax.plot([xl, xe], [ly, ly], color=lev, lw=1.6, zorder=2)
        ax.scatter([xe], [ly], s=55, color=lev, zorder=4)
    vs.header(fig, "How infection moves between children and mosquitoes in the model")
    fig.subplots_adjust(left=0.01, right=0.99, top=0.91, bottom=0.01)
    vs.save(fig, NAME)


def main():
    for theme in ("light", "dark"):
        draw(theme)


if __name__ == "__main__":
    main()
