"""Step 3, sub-question 2, Figure 4: map of weighted malaria prevalence by region.

Run with:  cd Code && uv run python 10_fig4_region_map.py   (after 09_regional_prevalence.py)

Reads   outputs/tables/regional_prevalence.csv
        ../Attachments/Region/UDHS_Regions_2019.shp (never modified)
Writes  outputs/figures/fig4_region_map.png        (light)
        outputs/figures/dark/fig4_region_map.png   (dark)

Shapefile names are matched to the DHS region names; "South Central" and "North Central" are
DHS South Buganda and North Buganda. Bukedi appears twice in the shapefile with identical
geometry; the duplicate is dropped. The script fails if any region is left unmatched.
"""

from __future__ import annotations

from pathlib import Path

import geopandas as gpd
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from shapely.ops import polylabel

import viz_style as vs

CODE = Path(__file__).resolve().parent
TABLE = CODE / "outputs" / "tables" / "regional_prevalence.csv"
SHAPE = CODE.parent / "Attachments" / "Region" / "UDHS_Regions_2019.shp"
NAME = "fig4_region_map"

SHAPE_TO_DHS = {"South Central": "South Buganda", "North Central": "North Buganda"}
# The outcome has its own colour, distinct from the three factor groups, in every figure
OUTCOME = {"light": "#7b3294", "dark": "#c58fe0"}
# Regions too small to hold their label inside: label offset (points) with a leader line
OFFSET = {"Kampala": (60, -55)}


def load() -> gpd.GeoDataFrame:
    rg = gpd.read_file(SHAPE)
    rg = rg.drop_duplicates(subset="Name").copy()
    rg["region"] = rg["Name"].replace(SHAPE_TO_DHS)
    t = pd.read_csv(TABLE)
    m = rg.merge(t, on="region", how="outer", indicator=True)
    assert (m["_merge"] == "both").all(), f"unmatched regions: {m.loc[m['_merge'] != 'both', 'region'].tolist()}"
    return m.drop(columns="_merge")


def draw(m: gpd.GeoDataFrame, theme: str) -> None:
    th = vs.use(theme)
    cmap = LinearSegmentedColormap.from_list("outcome", [th.surface, OUTCOME[theme]])
    vmax = 5 * (int(m["pct_weighted"].max() // 5) + 1)
    fig, ax = plt.subplots(figsize=(12, 12))
    m.plot(column="pct_weighted", cmap=cmap, vmin=0, vmax=vmax, ax=ax,
           edgecolor=th.text_secondary, linewidth=0.8)
    ax.set_axis_off()
    ax.set_aspect("equal")
    halo = [pe.withStroke(linewidth=3, foreground=th.surface)]
    for _, r in m.iterrows():
        # Pole of inaccessibility: the interior point farthest from the boundary, so the label
        # sits well inside irregular regions (representative_point() can fall on an edge)
        geom = r.geometry if r.geometry.geom_type == "Polygon" else max(r.geometry.geoms, key=lambda g: g.area)
        p = polylabel(geom, tolerance=0.005)
        text = f"{r['region']}\n{r['pct_weighted']:.1f}%"
        if r["region"] in OFFSET:
            ax.annotate(text, (p.x, p.y), textcoords="offset points", xytext=OFFSET[r["region"]],
                        ha="left", va="center", fontsize=vs.ANNOT, color=th.text_primary, path_effects=halo,
                        arrowprops=dict(arrowstyle="-", lw=0.8, color=th.text_secondary, shrinkA=2, shrinkB=2))
            ax.scatter([p.x], [p.y], s=18, color=th.text_primary, zorder=5)
        else:
            ax.text(p.x, p.y, text, ha="center", va="center", fontsize=vs.ANNOT, color=th.text_primary,
                    path_effects=halo, linespacing=1.1)
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(0, vmax))
    cb = fig.colorbar(sm, ax=ax, fraction=0.03, pad=0.01, shrink=0.6)
    cb.set_label("Children positive (%), weighted", fontsize=13)
    cb.outline.set_edgecolor(th.text_secondary)
    vs.header(fig, "Malaria prevalence in children under five, by region")
    vs.source_note(fig, "Source: Uganda Malaria Indicator Survey 2018–19 (DHS Program), microscopy, 7,053 children "
                        "in 316 located clusters, weighted. Region boundaries: UDHS_Regions_2019 shapefile.")
    vs.layout(fig, top=0.95)
    vs.save(fig, NAME)


def main() -> None:
    m = load()
    print(f"regions mapped: {len(m)}")
    for theme in ("light", "dark"):
        draw(m, theme)


if __name__ == "__main__":
    main()
