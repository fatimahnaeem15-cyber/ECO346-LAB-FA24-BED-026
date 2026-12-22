"""ECO346 Lab Exam, Q14 (FA24-BED-026), district change D2: the foreign-remittance Fisher-Jenks map with seven classes beside the five-class map.
Reads every file straight from the course repository (no local copies). Run from the repo root: python code/q14_d2.py"""
import numpy as np, pandas as pd, geopandas as gpd, mapclassify as mc, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Patch
plt.rcParams["svg.fonttype"] = "none"; plt.rcParams["font.family"] = "DejaVu Sans"; plt.rcParams["hatch.linewidth"] = 0.6

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
GRAY = "#b3b3b3"
N = 26                                              # FA24-BED-026
K_DISTRICT = ((N - 1) % 126) + 1                    # focus district number

# =====================================================================
# PART (Q14, D2): seven Fisher-Jenks classes beside the five-class map
# =====================================================================
hh = pd.read_csv(BASE + "pslm_hh_subset.csv")
codes = pd.read_csv(BASE + "geo/pslm2019_district_codes.csv")
gmap = gpd.read_file(BASE + "geo/pak_districts_pslm2019.gpkg")
hh["recv"] = np.where(hh.hh_inc_remit_for.isna(), np.nan, (hh.hh_inc_remit_for > 0).astype(float))
valid = hh.dropna(subset=["recv"])
share = valid.groupby("dist_code").apply(lambda x: np.average(x.recv, weights=x.hhweight) * 100, include_groups=False).rename("share")
tab = share.to_frame().join(hh.groupby("dist_code").size().rename("n_hh"))
tab["name"] = codes.set_index("dist_code").pslm_name
J = gmap.merge(tab, on="dist_code", how="left")

fd = codes.iloc[K_DISTRICT - 1]; f = tab.loc[int(fd.dist_code)]
fj5 = mc.FisherJenks(tab.share.values, k=5).bins
fj7 = mc.FisherJenks(tab.share.values, k=7).bins
cls5 = lambda s: np.searchsorted(fj5, np.asarray(s, dtype=float), side="left")
cls7 = lambda s: np.searchsorted(fj7, np.asarray(s, dtype=float), side="left")
print("\nfocus district:", K_DISTRICT, fd.pslm_name, "| share %.2f | households %d" % (f.share, f.n_hh))
print("five-class FJ breaks (upper limits):", np.round(fj5, 2).tolist(), "| focus class:", int(cls5(f.share)) + 1)
print("seven-class FJ breaks (upper limits):", np.round(fj7, 2).tolist(), "| focus class:", int(cls7(f.share)) + 1)
print("seven-class sizes:", np.bincount(cls7(tab.share), minlength=7).tolist(), "| five-class sizes:", np.bincount(cls5(tab.share), minlength=5).tolist())
print("districts with fewer than 50 households:", tab[tab.n_hh < 50].name.tolist())

PAL5 = ["#f1eef6", "#bdc9e1", "#74a9cf", "#2b8cbe", "#045a8d"]
ramp = LinearSegmentedColormap.from_list("pal", PAL5)
PAL7 = [ramp(x) for x in np.linspace(0, 1, 7)]
PROJ = "+proj=aea +lat_1=24 +lat_2=36 +lat_0=30 +lon_0=70 +datum=WGS84 +units=m +no_defs"
P = J.to_crs(PROJ); P["geometry"] = P.geometry.simplify(1500, preserve_topology=True)
P["c5"] = np.where(P.share.notna(), cls5(P.share.fillna(0)), np.nan)
P["c7"] = np.where(P.share.notna(), cls7(P.share.fillna(0)), np.nan)
small = P[P.n_hh < 50]

def draw(ax, col, pal, title):
    P.plot(ax=ax, color=GRAY, edgecolor="white", linewidth=0.3)
    ok = P[P[col].notna()]
    ok.plot(ax=ax, color=[pal[int(c)] for c in ok[col]], edgecolor="white", linewidth=0.3)
    small.plot(ax=ax, facecolor="none", edgecolor="black", hatch="////", linewidth=0.3)
    for _, r in P[P.share.isna()].iterrows():
        p = r.geometry.representative_point()
        ax.annotate("not surveyed", (p.x, p.y), ha="center", va="center", fontsize=5.5, style="italic", color="#222")
    fp = P[P.dist_code == int(fd.dist_code)].geometry.iloc[0].representative_point()
    ax.annotate(fd.pslm_name.title(), (fp.x, fp.y), xytext=(fp.x - 1.25e6, fp.y + 1.0e5), ha="right", va="center", fontsize=7.5, weight="bold", color="#d7301f",
                arrowprops=dict(arrowstyle="-", color="#d7301f", lw=0.8))
    ax.set_axis_off(); ax.set_title(title, fontsize=9.5, loc="left")

def legend(fig, bins_, pal, title, y):
    lo = [0.0] + list(bins_[:-1])
    h = [Patch(facecolor=pal[i], edgecolor="#777", label="%.1f to %.1f" % (lo[i], bins_[i])) for i in range(len(bins_))]
    h += [Patch(facecolor=GRAY, label="Not surveyed"), Patch(facecolor="white", edgecolor="black", hatch="////", label="Fewer than 50 households")]
    fig.legend(handles=h, title=title, loc="lower center", ncol=len(h), fontsize=7.2, title_fontsize=8, frameon=False, bbox_to_anchor=(0.5, y))

fig, axs = plt.subplots(1, 2, figsize=(15, 7.6))
draw(axs[0], "c5", PAL5, "Five Fisher-Jenks classes (Assignment 4 map)")
draw(axs[1], "c7", PAL7, "Seven Fisher-Jenks classes")
fig.suptitle("Households receiving foreign remittances, % of households, PSLM 2019-20", fontsize=11.5, x=0.02, ha="left", y=0.985)
fig.text(0.02, 0.945, "Source: PSLM 2019-20 household file (survey-weighted, weights = hhweight); district boundaries pak_districts_pslm2019.", fontsize=7.5, color="#444")
fig.text(0.02, 0.925, "Projection: Albers equal-area conic (standard parallels 24N and 36N, central meridian 70E). Gray = not surveyed (Gilgit-Baltistan, Azad Jammu and Kashmir, five Balochistan districts).", fontsize=7.5, color="#444")
legend(fig, fj5, PAL5, "Left map classes (% of households)", 0.06)
legend(fig, fj7, PAL7, "Right map classes (% of households)", 0.0)
fig.subplots_adjust(top=0.88, bottom=0.17, left=0.01, right=0.99, wspace=0.02)
fig.savefig("figures/fig_d2_five_vs_seven_classes.svg", bbox_inches="tight", pad_inches=0.15); plt.close(fig)
