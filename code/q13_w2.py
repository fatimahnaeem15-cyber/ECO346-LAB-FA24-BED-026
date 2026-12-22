"""ECO346 Lab Exam, Q13 (FA24-BED-026), world change W2: the 2023 remittances map in Robinson beside Equal Earth, and area shares in Robinson.
Reads every file straight from the course repository (no local copies). Run from the repo root: python code/q13_w2.py"""
import numpy as np, pandas as pd, geopandas as gpd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm
from matplotlib.patches import Patch
plt.rcParams["svg.fonttype"] = "none"; plt.rcParams["font.family"] = "DejaVu Sans"; plt.rcParams["hatch.linewidth"] = 0.6

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
GRAY = "#b3b3b3"
RAW = BASE + "external/wb_remittances_raw/"
N = 26                                              # FA24-BED-026
K_COUNTRY = ((N - 1) % 217) + 1                     # focus country number

# =====================================================================
# PART 1 (Q13, W2): Robinson beside Equal Earth, area shares in Robinson
# =====================================================================
raw = pd.read_csv(RAW + "API_BX.TRF.PWKR.DT.GD.ZS_DS2_en_csv_v2_11345.csv", skiprows=4, encoding="utf-8-sig")
raw = raw.loc[:, ~raw.columns.str.startswith("Unnamed")]
meta = pd.read_csv(RAW + "Metadata_Country_API_BX.TRF.PWKR.DT.GD.ZS_DS2_en_csv_v2_11345.csv", encoding="utf-8-sig")
econ = raw.merge(meta[["Country Code", "Region"]], on="Country Code")
econ = econ[econ.Region.notna()]                    # aggregates have no Region
r23 = econ.set_index("Country Code")["2023"].dropna().rename("r23")

world = gpd.read_file(BASE + "geo/world_ne110.gpkg")
world["key"] = world["ISO_A3_EH"]
world.loc[world.ADM0_A3 == "KOS", "key"] = "XKX"    # Kosovo recoded (KOS -> XKX)
world = world.merge(r23, left_on="key", right_index=True, how="left")
focus_c = pd.read_csv(BASE + "countries.csv").iloc[K_COUNTRY - 1]
print("focus country:", K_COUNTRY, focus_c.country, focus_c.iso3)
print("map units with a 2023 value:", int(world.r23.notna().sum()))

ROB = "ESRI:54030"
w = world[world.CONTINENT != "Antarctica"].copy()
shares = {}
for name, crs in [("Equal Earth", 8857), ("Robinson", ROB)]:
    a = w.to_crs(crs).area
    shares[name] = (a.groupby(w.CONTINENT).sum() / a.sum() * 100).round(1)
print("\ncontinent shares of area (%, Antarctica excluded)\n", pd.DataFrame(shares))
fa = world[world.key == focus_c.iso3]
a_rob = fa.to_crs(ROB).area.sum(); a_ee = fa.to_crs(8857).area.sum()
print("\n%s area, Robinson / Equal Earth = %.4f -> %.2f" % (focus_c.country, a_rob / a_ee, a_rob / a_ee))

bins = [0, 1, 2, 5, 10, 20, 100]
cmap7 = plt.get_cmap("YlGnBu", len(bins) - 1); norm7 = BoundaryNorm(bins, cmap7.N)
labs = ["0-1", "1-2", "2-5", "5-10", "10-20", "20+"]
fig, axs = plt.subplots(1, 2, figsize=(16, 5.6))
for ax, crs, nm, code in [(axs[0], ROB, "Robinson", "ESRI:54030"), (axs[1], 8857, "Equal Earth", "EPSG:8857")]:
    d = w.to_crs(crs)
    d.plot(ax=ax, color=GRAY, edgecolor="white", linewidth=0.25)
    d[d.r23.notna()].plot(ax=ax, column="r23", cmap=cmap7, norm=norm7, edgecolor="white", linewidth=0.25)
    ax.set_axis_off()
    ax.set_title(nm + "\nPersonal remittances received, % of GDP, 2023\nSource: World Bank WDI, BX.TRF.PWKR.DT.GD.ZS", fontsize=9.5, loc="left")
    ax.text(0.0, -0.02, "Projection: %s (%s). Antarctica omitted. Gray = no data." % (nm, code), transform=ax.transAxes, fontsize=7.5, color="#444", va="top")
h = [Patch(facecolor=cmap7(i), label=l + " %") for i, l in enumerate(labs)] + [Patch(facecolor=GRAY, label="No data")]
axs[1].legend(handles=h, title="Remittances received,\n% of GDP, 2023", loc="lower left", fontsize=7.5, title_fontsize=8, frameon=False, bbox_to_anchor=(0.0, 0.05))
fig.tight_layout(); fig.subplots_adjust(top=0.84, bottom=0.08)
fig.savefig("figures/fig_w2_robinson_vs_equal_earth.svg", bbox_inches="tight", pad_inches=0.15); plt.close(fig)
