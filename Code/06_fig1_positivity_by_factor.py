"""Step 3, sub-question 1, Figure 1: share of children testing positive, by category of each
categorical factor.

Run with:  cd Code && uv run python 06_fig1_positivity_by_factor.py   (after 04_merge_env.py)

Reads   outputs/data/analysis.parquet
Writes  outputs/figures/fig1_positivity_by_factor.png        (light)
        outputs/figures/dark/fig1_positivity_by_factor.png   (dark)
        outputs/tables/fig1_positivity_by_factor.csv          (the numbers plotted)

Unweighted: the figure describes the 7,053 children the model will use. Positivity is the
microscopy result hml32. A child missing a factor (41 for IRS, 4 for wall) is left out of
that factor's panel only. Age is shown in 12-month bands for display; the model uses
months. No model, no test, and no uncertainty interval: the intervals need the survey
design, which is a step 4 decision.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import pandas as pd

import viz_style as vs

CODE = Path(__file__).resolve().parent
DATA = CODE / "outputs" / "data" / "analysis.parquet"
TABLES = CODE / "outputs" / "tables"
NAME = "fig1_positivity_by_factor"

# (column, panel title, {code: category label} in display order, group)
PANELS = [
    ("age_band", "Age (months)", {0: "0–11", 1: "12–23", 2: "24–35", 3: "36–47", 4: "48–59"}, "child"),
    ("hv104", "Sex", {1: "Male", 2: "Female"}, "child"),
    ("hml19", "Slept under a treated net", {0: "No", 1: "Yes"}, "child"),
    ("hv253", "Dwelling sprayed (IRS)", {0: "No", 1: "Yes"}, "household"),
    ("hv270", "Wealth quintile", {1: "Poorest", 2: "Poorer", 3: "Middle", 4: "Richer", 5: "Richest"}, "household"),
    ("hv025", "Residence", {1: "Urban", 2: "Rural"}, "household"),
    ("floor_finished", "Floor", {0: "Not finished", 1: "Finished"}, "household"),
    ("wall_finished", "Wall", {0: "Not finished", 1: "Finished"}, "household"),
    ("roof_finished", "Roof", {0: "Not finished", 1: "Finished"}, "household"),
]
# Colour belongs to the factor group, so it is the same in every figure: child factors take
# the first series colour, household factors the second, environmental factors the third.
GROUP_COLOUR = {"child": 0, "household": 1, "environment": 2}
GROUP_LABEL = {"child": "Child factor", "household": "Household factor"}


def table(d: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for col, title, cats, group in PANELS:
        for code, label in cats.items():
            sub = d[d[col] == code]
            rows.append({"factor": title, "column": col, "code": code, "category": label, "group": group,
                         "children": len(sub), "positive": int(sub["hml32"].sum()),
                         "pct_positive": 100 * sub["hml32"].mean() if len(sub) else float("nan")})
    return pd.DataFrame(rows)


def draw(t: pd.DataFrame, overall: float, n: int, theme: str) -> None:
    th = vs.use(theme)
    fig, axes = plt.subplots(3, 3, figsize=(15, 13), sharey=True)
    ymax = max(30, 5 * (int(t["pct_positive"].max() // 5) + 2))
    for ax, (col, title, cats, group) in zip(axes.flat, PANELS):
        s = t[t["column"] == col]
        colour = th.series[GROUP_COLOUR[group]]
        bars = ax.bar(s["category"], s["pct_positive"], color=colour, width=0.66, zorder=2)
        ax.axhline(overall, color=th.muted, lw=1.2, zorder=3)
        for b, (_, r) in zip(bars, s.iterrows()):
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + ymax * 0.015,
                    f"{r['pct_positive']:.1f}%\nn={r['children']:,}", ha="center", va="bottom",
                    fontsize=10.5, color=th.text_secondary, linespacing=1.1, zorder=4,
                    path_effects=[pe.withStroke(linewidth=3, foreground=th.surface)])
        ax.set_title(title, fontsize=15, color=th.text_primary, loc="left", pad=8)
        ax.set_ylim(0, ymax)
        ax.grid(axis="x", visible=False)
        if len(cats) > 3:
            ax.tick_params(axis="x", labelsize=11.5)
    for ax in axes[:, 0]:
        ax.set_ylabel("Children positive (%)")
    handles = [plt.Rectangle((0, 0), 1, 1, color=th.series[GROUP_COLOUR[g]]) for g in GROUP_LABEL]
    handles.append(plt.Line2D([0], [0], color=th.muted, lw=1.2))
    labels = list(GROUP_LABEL.values()) + [f"All children ({overall:.1f}%)"]
    fig.legend(handles, labels, loc="upper right", ncol=3, bbox_to_anchor=(0.995, 0.995), fontsize=13)
    vs.header(fig, "Children testing positive for malaria, by factor")
    vs.source_note(fig, f"Source: Uganda Malaria Indicator Survey 2018–19 (DHS Program). Microscopy result; "
                        f"{n:,} children aged 0–59 months in located clusters; unweighted.")
    vs.layout(fig, top=0.93)
    vs.save(fig, NAME)


def main() -> None:
    d = pd.read_parquet(DATA)
    d["age_band"] = (d["hml16a"] // 12).clip(upper=4)
    t = table(d)
    overall = 100 * d["hml32"].mean()
    TABLES.mkdir(parents=True, exist_ok=True)
    t.to_csv(TABLES / f"{NAME}.csv", index=False)
    print(t.to_string(index=False))
    print(f"\nall children: {len(d):,}; positive {int(d['hml32'].sum()):,} ({overall:.2f}%)")
    for theme in ("light", "dark"):
        draw(t, overall, len(d), theme)


if __name__ == "__main__":
    main()
