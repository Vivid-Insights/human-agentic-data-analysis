"""Step 3, sub-question 1, Figure 2: share of children testing positive in each survey
cluster, against each environmental factor.

Run with:  cd Code && uv run python 07_fig2_positivity_by_environment.py   (after 04_merge_env.py)

Reads   outputs/data/analysis.parquet
Writes  outputs/figures/fig2_positivity_by_environment.png        (light)
        outputs/figures/dark/fig2_positivity_by_environment.png   (dark)
        outputs/tables/fig2_binned_positivity.csv                  (the binned line, per panel)

Unit of a point: one cluster in one interview month. Environmental values are the same for
every child in that cell, so plotting children would stack them on one vertical line. Two
clusters were interviewed across both months and so give two points each.
Point size: number of children tested in the cell. y: unweighted share positive (hml32).
Line: the pooled share positive (all positives / all children) within each tenth of the
cells, ordered by the factor - a summary of the observations, not a fitted model.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import viz_style as vs

CODE = Path(__file__).resolve().parent
DATA = CODE / "outputs" / "data" / "analysis.parquet"
TABLES = CODE / "outputs" / "tables"
NAME = "fig2_positivity_by_environment"
N_BINS = 10
ENV_COLOUR = 2  # environmental factors take the third series colour in every figure

PANELS = [
    ("precip_lag1", "Rainfall, month before", "mm"),
    ("precip_lag2", "Rainfall, two months before", "mm"),
    ("soil_moisture", "Soil moisture, month before", "m³/m³"),
    ("temp_day_lag1", "Day surface temperature, month before", "°C"),
    ("temp_day_lag2", "Day surface temperature, two months before", "°C"),
    ("ALT_DEM", "Altitude", "m"),
    ("temp_night_lag1", "Night surface temperature, month before", "°C"),
    ("temp_night_lag2", "Night surface temperature, two months before", "°C"),
    ("ndvi_lag1", "Vegetation (NDVI), month before", "index"),
    ("evi_lag1", "Vegetation (EVI), month before", "index"),
]


def cells(d: pd.DataFrame) -> pd.DataFrame:
    cols = [c for c, _, _ in PANELS]
    g = d.groupby(["hv001", "hv008"])
    c = g[cols].first()
    assert (g[cols].nunique() <= 1).all().all(), "an environmental value varies within a cluster-month"
    c["children"] = g.size()
    c["positive"] = g["hml32"].sum()
    c["pct_positive"] = 100 * c["positive"] / c["children"]
    return c.reset_index()


def binned(c: pd.DataFrame, col: str) -> pd.DataFrame:
    s = c.sort_values(col).reset_index(drop=True)
    s["bin"] = np.arange(len(s)) * N_BINS // len(s)
    b = s.groupby("bin").agg(x_mid=(col, "median"), x_min=(col, "min"), x_max=(col, "max"),
                             cells=(col, "size"), children=("children", "sum"), positive=("positive", "sum"))
    b["pct_positive"] = 100 * b["positive"] / b["children"]
    b.insert(0, "factor", col)
    return b.reset_index()


def draw(c: pd.DataFrame, bins: dict, n_children: int, theme: str) -> None:
    th = vs.use(theme)
    fig, axes = plt.subplots(4, 3, figsize=(15, 17), sharey=True)
    ymax = 5 * (int(c["pct_positive"].max() // 5) + 1)
    colour = th.series[ENV_COLOUR]
    for ax, (col, title, unit) in zip(axes.flat, PANELS):
        ax.scatter(c[col], c["pct_positive"], s=6 + 3 * c["children"], color=colour, alpha=0.45,
                   edgecolors="none", zorder=2)
        b = bins[col]
        ax.plot(b["x_mid"], b["pct_positive"], color=th.text_primary, lw=2.2, marker="o", ms=5, zorder=3)
        ax.set_title(title, fontsize=14, color=th.text_primary, loc="left", pad=6)
        ax.set_xlabel(unit, fontsize=13)
        ax.set_ylim(-2, ymax)
    for ax in axes.flat[len(PANELS):]:
        ax.set_visible(False)
    for row in axes:
        row[0].set_ylabel("Children positive (%)")
    # Legend in the space left by the two empty panels
    sizes = [5, 20, 40]
    handles = [plt.scatter([], [], s=6 + 3 * n, color=colour, alpha=0.45, edgecolors="none") for n in sizes]
    handles.append(plt.Line2D([0], [0], color=th.text_primary, lw=2.2, marker="o", ms=5))
    labels = [f"One cluster, {n} children tested" for n in sizes] + \
             [f"Share positive in each tenth of the clusters"]
    fig.legend(handles, labels, loc="center", bbox_to_anchor=(0.68, 0.135), fontsize=13, labelspacing=1.3)
    vs.header(fig, "Children testing positive, by environmental factor of their cluster")
    vs.source_note(fig, f"Source: Uganda Malaria Indicator Survey 2018–19 (DHS Program); environmental values "
                        f"from CHIRPS, MODIS and SMAP via Google Earth Engine. {len(c)} cluster-months, "
                        f"{n_children:,} children; unweighted.")
    vs.layout(fig, top=0.95)
    vs.save(fig, NAME)


def main() -> None:
    d = pd.read_parquet(DATA)
    c = cells(d)
    print(f"cluster-month cells: {len(c)} ({c['hv001'].nunique()} clusters); children per cell "
          f"{c['children'].min()}–{c['children'].max()} (median {c['children'].median():.0f}); "
          f"cells with no positive child: {(c['positive'] == 0).sum()}; max cell positivity {c['pct_positive'].max():.1f}%")
    bins = {col: binned(c, col) for col, _, _ in PANELS}
    TABLES.mkdir(parents=True, exist_ok=True)
    pd.concat(bins.values()).to_csv(TABLES / "fig2_binned_positivity.csv", index=False)
    for col, b in bins.items():
        print(f"{col:<16} binned % positive, lowest to highest tenth: "
              + ", ".join(f"{v:.1f}" for v in b["pct_positive"]))
    for theme in ("light", "dark"):
        draw(c, bins, len(d), theme)


if __name__ == "__main__":
    main()
