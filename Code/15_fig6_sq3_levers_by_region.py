"""Step 3, sub-question 3, Figure 6: where the two scenario levers stand in each region.

Run with:  cd Code && uv run python 15_fig6_sq3_levers_by_region.py   (after 14_sq2_regional_ci.py)

Reads   outputs/data/analysis.parquet         (the 7,053 children)
        outputs/tables/sq2_regional_ci.csv    (regional prevalence and 95% CI, not recomputed)
Writes  outputs/tables/sq3_region_levers.csv  (weighted lever coverage per region; also read by the
                                               sub-question 3 model, so it is computed once)
        outputs/figures/fig6_sq3_levers_by_region.png (and dark/)

Coverage is measured over children, the model's population and the outcome's:
- sprayed: weighted share of children in a dwelling sprayed in the last 12 months (hv253 == 1),
  over children whose household answered yes or no (the 41 "don't know" are left out);
- finished roof: weighted share of children under a finished roof (roof_finished == 1).
Weight hv005 / 1e6. Three panels share the region axis, ordered by prevalence as in Figure 5.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import pandas as pd

import viz_style as vs

CODE = Path(__file__).resolve().parent
DATA = CODE / "outputs" / "data" / "analysis.parquet"
CI = CODE / "outputs" / "tables" / "sq2_regional_ci.csv"
TABLE = CODE / "outputs" / "tables" / "sq3_region_levers.csv"
NAME = "fig6_sq3_levers_by_region"
OUTCOME = {"light": "#7b3294", "dark": "#c58fe0"}   # prevalence colour, as in Figures 4 and 5
HOUSEHOLD = 1                                         # household factors: second series colour, as in Figures 1 and 3
REGIONS = {1: "Kampala", 2: "South Buganda", 3: "North Buganda", 4: "Busoga", 5: "Bukedi", 6: "Bugisu",
           7: "Teso", 8: "Karamoja", 9: "Lango", 10: "Acholi", 11: "West Nile", 12: "Bunyoro",
           13: "Tooro", 14: "Ankole", 15: "Kigezi"}


def coverage(d: pd.DataFrame) -> pd.DataFrame:
    d = d.assign(w=d["hv005"] / 1e6, irs=d["hv253"].astype("float"), roof=d["roof_finished"].astype("float"))
    rows = []
    for code, g in list(d.groupby("hv024")) + [(0, d)]:
        a = g[g["irs"].notna()]
        rows.append({"hv024": code, "region": REGIONS.get(code, "All regions"), "children": len(g),
                     "children_irs_known": len(a), "children_sprayed": int((a["irs"] == 1).sum()),
                     "pct_sprayed": 100 * (a["w"] * a["irs"]).sum() / a["w"].sum(),
                     "children_finished_roof": int((g["roof"] == 1).sum()),
                     "pct_finished_roof": 100 * (g["w"] * g["roof"]).sum() / g["w"].sum()})
    return pd.DataFrame(rows)


def draw(t: pd.DataFrame, theme: str) -> None:
    th = vs.use(theme)
    t = t.sort_values("pct").reset_index(drop=True)   # highest prevalence at the top
    y = list(range(len(t)))
    fig, axes = plt.subplots(1, 3, figsize=(15, 9.5), sharey=True, gridspec_kw={"width_ratios": [1.1, 1, 1]})
    halo = [pe.withStroke(linewidth=3, foreground=th.surface)]
    a = axes[0]
    a.hlines(y, t["ci_low"], t["ci_high"], color=OUTCOME[theme], lw=2.4, alpha=0.45)
    a.scatter(t["pct"], y, s=95, color=OUTCOME[theme], zorder=3)
    a.set_xlim(0, 50)
    a.set_title("Malaria prevalence (%)", loc="left", fontsize=14, color=th.text_primary)
    for ax, col, title in [(axes[1], "pct_sprayed", "Children in sprayed homes (%)"),
                           (axes[2], "pct_finished_roof", "Children under a finished roof (%)")]:
        c = th.series[HOUSEHOLD]
        ax.hlines(y, 0, t[col], color=th.grid, lw=2, zorder=1)
        ax.scatter(t[col], y, s=95, color=c, zorder=3)
        for yi, v in zip(y, t[col]):
            ax.annotate(f"{v:.0f}", (v, yi), textcoords="offset points", xytext=(9, 0), va="center",
                        fontsize=11.5, color=th.text_secondary, path_effects=halo)
        ax.set_xlim(0, 112)
        ax.set_xticks([0, 25, 50, 75, 100])
        ax.set_title(title, loc="left", fontsize=14, color=th.text_primary)
    for ax in axes:
        ax.grid(axis="y", visible=False)
    axes[0].set_yticks(y, t["region"], fontsize=13.5)
    vs.header(fig, "Malaria prevalence and the two scenario levers, by region")
    vs.source_note(fig, "Source: Uganda Malaria Indicator Survey 2018–19 (DHS Program); 7,053 children in 316 located "
                        "clusters; weighted. Prevalence with 95% CI as in Figure 5.")
    vs.layout(fig, top=0.92)
    vs.save(fig, NAME)


def main() -> None:
    d = pd.read_parquet(DATA)
    cov = coverage(d)
    cov.to_csv(TABLE, index=False)
    print(cov.round(1).to_string(index=False))
    ci = pd.read_csv(CI)[["region", "pct", "ci_low", "ci_high"]]
    t = ci.merge(cov, on="region", how="left", validate="one_to_one")
    assert t["pct_sprayed"].notna().all() and len(t) == 15
    for theme in ("light", "dark"):
        draw(t, theme)


if __name__ == "__main__":
    main()
