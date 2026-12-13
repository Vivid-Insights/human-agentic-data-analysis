"""Step 4, sub-question 3, Figure 8: compartments over time when spraying and roofs are raised together.

Run with:  cd Code && uv run python 20_fig8_sq3_compartments.py   (after 19_sq3_transmission_seis.py)

Reads   outputs/tables/sq3_seis_curves.csv    (central-parameter simulations; no model is run here)
        outputs/tables/sq3_seis_results.csv   (R_c now and with both levers, for the panel titles)
Writes  outputs/figures/fig8_sq3_compartments.png (and dark/)

Columns: the three regions chosen by the rule fixed before the model was run (highest prevalence, highest current
spraying, median prevalence). Top row: children infected (I) and in the prepatent stage (E). Bottom row: mosquitoes
infectious (I) and infected but not yet infectious (E). The susceptible compartment is the remainder in each row.
First 36 months after both levers are raised at month 0.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

import viz_style as vs

CODE = Path(__file__).resolve().parent
CURVES = CODE / "outputs" / "tables" / "sq3_seis_curves.csv"
RESULTS = CODE / "outputs" / "tables" / "sq3_seis_results.csv"
NAME = "fig8_sq3_compartments"
REGIONS = ["Karamoja", "Bukedi", "Teso"]
CHILD = {"light": "#7b3294", "dark": "#c58fe0"}      # outcome colour, as in Figures 5-7
MOSQ = {"light": "#8c6d1f", "dark": "#d4a72c"}       # mosquitoes: a colour used for nothing else
MONTH = 365.25 / 12


def draw(c: pd.DataFrame, res: pd.DataFrame, theme: str) -> None:
    th = vs.use(theme)
    fig, axes = plt.subplots(2, 3, figsize=(15, 9.5), sharex=True)
    for j, rn in enumerate(REGIONS):
        g = c[(c.region == rn) & (c.scenario == "combined") & (c.day <= 36 * MONTH + 1)]
        t = g["day"] / MONTH
        r = res.loc[rn]
        top, bot = axes[0, j], axes[1, j]
        top.plot(t, 100 * g["children_I"], color=CHILD[theme], lw=2.6, label="Infected (I)")
        top.plot(t, 100 * g["children_E"], color=CHILD[theme], lw=1.8, ls="--", label="Prepatent (E)")
        top.axhline(1, color=th.muted, lw=1.0, ls=":")
        bot.plot(t, 100 * g["mosq_I"], color=MOSQ[theme], lw=2.6, label="Infectious (I)")
        bot.plot(t, 100 * g["mosq_E"], color=MOSQ[theme], lw=1.8, ls="--", label="Infected, not yet infectious (E)")
        top.set_title(f"{rn}\n$R_c$ {r['Rc_current']:.1f} now, {r['Rc_combined']:.2f} with both levers",
                      loc="left", fontsize=14, color=th.text_primary)
        for ax in (top, bot):
            ax.set_ylim(bottom=0)
            ax.set_xlim(0, 36)
            ax.set_xticks([0, 6, 12, 18, 24, 30, 36])
        bot.set_xlabel("Months after both levers are raised")
    axes[0, 0].set_ylabel("Children (%)")
    axes[1, 0].set_ylabel("Mosquitoes (%)")
    axes[0, 0].legend(loc="upper right", fontsize=12)
    axes[1, 0].legend(loc="upper right", fontsize=12)
    vs.header(fig, "Children and mosquitoes by compartment after spraying and roofs are raised together")
    vs.source_note(fig, "Model calibrated to each region's prevalence in the Uganda Malaria Indicator Survey 2018–19; "
                        "central parameter values. Spraying raised to 90% of children and finished roofs to 73.7% where "
                        "below it. Dotted line: 1% of children.")
    vs.layout(fig, top=0.92)
    vs.save(fig, NAME)


def main() -> None:
    c = pd.read_csv(CURVES)
    res = pd.read_csv(RESULTS).set_index("region")
    for theme in ("light", "dark"):
        draw(c, res, theme)


if __name__ == "__main__":
    main()
