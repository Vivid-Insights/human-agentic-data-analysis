"""Step 3, sub-question 3, Appendix Figure A2 (Figure 7 in the report until 2026-12-13): share of children testing positive in the four groups the
transmission model uses, sprayed or not x finished roof or not.

Run with:  cd Code && uv run python 15b_figA2_sq3_irs_roof_groups.py   (after 04_merge_env.py)

Reads   outputs/data/analysis.parquet
Writes  outputs/tables/sq3_irs_roof_groups.csv
        outputs/figures/figA2_sq3_irs_roof_groups.png (and dark/)

Unweighted, like Figure 2: it describes the children behind the model's groups. The 41 children
whose household did not know whether it had been sprayed are left out. Descriptive only; the
adjusted associations remain those of Figure 4.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import pandas as pd

import viz_style as vs

CODE = Path(__file__).resolve().parent
DATA = CODE / "outputs" / "data" / "analysis.parquet"
TABLE = CODE / "outputs" / "tables" / "sq3_irs_roof_groups.csv"
NAME = "figA2_sq3_irs_roof_groups"
HOUSEHOLD = 1   # household factors: second series colour, as in Figures 2, 4 and 7

GROUPS = [(0, 0, "Not sprayed,\nroof not finished"), (0, 1, "Not sprayed,\nfinished roof"),
          (1, 0, "Sprayed,\nroof not finished"), (1, 1, "Sprayed,\nfinished roof")]


def table(d: pd.DataFrame) -> pd.DataFrame:
    d = d[d["hv253"].notna()]
    rows = []
    for irs, roof, label in GROUPS:
        g = d[(d["hv253"] == irs) & (d["roof_finished"] == roof)]
        rows.append({"sprayed": irs, "finished_roof": roof, "group": label.replace("\n", " "),
                     "children": len(g), "positive": int(g["hml32"].sum()),
                     "pct_positive": 100 * g["hml32"].mean(), "clusters": g["hv001"].nunique()})
    return pd.DataFrame(rows)


def draw(t: pd.DataFrame, overall: float, n: int, theme: str) -> None:
    th = vs.use(theme)
    fig, ax = plt.subplots(figsize=(12, 8))
    x = range(len(t))
    bars = ax.bar(x, t["pct_positive"], color=th.series[HOUSEHOLD], width=0.62, zorder=2)
    ax.axhline(overall, color=th.muted, lw=1.3, zorder=3)
    halo = [pe.withStroke(linewidth=3, foreground=th.surface)]
    for b, (_, r) in zip(bars, t.iterrows()):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.4,
                f"{r['pct_positive']:.1f}%\nn={r['children']:,}", ha="center", va="bottom", fontsize=12.5,
                color=th.text_secondary, path_effects=halo, zorder=4, linespacing=1.15)
    ax.set_xticks(list(x), [g[2] for g in GROUPS], fontsize=13)
    ax.set_ylabel("Children positive (%)")
    ax.set_ylim(0, 5 * (int(t["pct_positive"].max() // 5) + 2))
    ax.grid(axis="x", visible=False)
    ax.legend([plt.Line2D([0], [0], color=th.muted, lw=1.3)], [f"All {n:,} children ({overall:.1f}%)"],
              loc="upper right", fontsize=13)
    vs.header(fig, "Children testing positive, by spraying and roof material")
    vs.source_note(fig, f"Source: Uganda Malaria Indicator Survey 2018–19 (DHS Program); microscopy; {n:,} children "
                        "whose household knew whether it had been sprayed; unweighted.")
    vs.layout(fig, top=0.93)
    vs.save(fig, NAME)


def main() -> None:
    d = pd.read_parquet(DATA)
    t = table(d)
    t.to_csv(TABLE, index=False)
    known = d[d["hv253"].notna()]
    overall = 100 * known["hml32"].mean()
    print(t.round(2).to_string(index=False))
    print(f"children with known spraying status: {len(known):,}; positive {int(known['hml32'].sum())} ({overall:.2f}%)")
    assert t["children"].sum() == len(known)
    for theme in ("light", "dark"):
        draw(t, overall, len(known), theme)


if __name__ == "__main__":
    main()
