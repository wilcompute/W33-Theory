"""Figures for 'Couplings from geometry' (Pass 12801). Reads the archived data/*.json and writes PDF figures.
usage: python papers/couplings_from_geometry/make_figures.py"""
import glob, json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); D = os.path.join(ROOT, "data"); OUT = os.path.join(HERE, "figs")
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"; INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "lines.linewidth": 2, "legend.frameon": False})
def best_by_S(pattern):
    best = {}
    for p in glob.glob(os.path.join(D, pattern)):
        r = json.load(open(p)); S = float(r["S"])
        if S not in best or r["E0_per_plaq"] < best[S]["E0_per_plaq"]: best[S] = r
    return best
# ---- Figure 1: g^2 S/2 vs S at U = 0 (L = 6 and L = 8)
L6 = {**best_by_S("explore_pass12793_jastrow_S*_U0.0_*_L6_V0.0*.json"), **best_by_S("explore_pass12798_halfspin_S2_*_U0.0_*_L6_V0.0_*.json")}
L8 = {**best_by_S("explore_pass12793_jastrow_S*_U0.0_*_L8_V0.0*.json"), **best_by_S("explore_pass12798_halfspin_S2_*_U0.0_*_L8_V0.0_*.json")}
fig, ax = plt.subplots(figsize=(3.4, 2.5))
for data, col, mk, lab in ((L6, BLUE, "o", "L = 6"), (L8, ORANGE, "s", "L = 8")):
    S = np.array(sorted(data)); y = np.array([np.mean(data[s]["g2_by_q"]) * s / 2 for s in S])
    e = np.array([np.mean(data[s]["g2_err"]) / np.sqrt(len(data[s]["g2_err"])) * s / 2 for s in S])
    ax.errorbar(S, y, yerr=e, fmt=mk, color=col, ms=5, mec="white", mew=0.8, elinewidth=1, capsize=0, label=lab, zorder=3)
ax.axhline(1.0, color=INK2, lw=1, ls="--", zorder=1); ax.text(0.55, 1.06, r"law: $g^2 = 2/S$, i.e. $\alpha = 1/(2\pi S)$", color=INK2, ha="left", fontsize=7.5)
ax.set_xscale("log"); ax.set_xlabel("link spin $S$"); ax.set_ylabel(r"$g^2 S/2$  (pure ring exchange)"); ax.set_ylim(0.8, 1.1)
ax.set_xticks([0.5, 1, 2, 4, 8, 16, 22]); ax.set_xticklabels(["1/2", "1", "2", "4", "8", "16", "22"]); ax.legend(loc="lower right")
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig_link_law.pdf")); fig.savefig(os.path.join(OUT, "fig_link_law.png"), dpi=150); plt.close(fig)
# ---- Figure 2: curvature trichotomy (measured vs refined prediction)
T = json.load(open(os.path.join(D, "explore_pass12799_curvature.json")))["curvature_trichotomy"]
labels = ["hyperbolic\n$k=12$", "hyperbolic\n$k=16$", "flat\nrotor", "compact\n$S=16$"]; order = ["hyperbolic k=12", "hyperbolic k=16", "flat rotor", "compact S=16"]
TT = {t["label"]: t for t in T}
fig, ax = plt.subplots(figsize=(3.4, 2.4)); x = np.arange(4)
ax.errorbar(x, [TT[o]["g2"] for o in order], yerr=[TT[o]["g2_err"] for o in order], fmt="o", color=BLUE, ms=6, mec="white", mew=0.8, label="measured (GFMC)", zorder=3)
ax.plot(x, [TT[o]["pred_refined"] for o in order], "_", color=ORANGE, ms=18, mew=2.2, label="prediction", zorder=2)
ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=8); ax.set_ylabel(r"$g^2$ at $U = 0.5$"); ax.legend(loc="upper left", fontsize=8)
ax.annotate(r"phase-space curvature: negative $\rightarrow$ flat $\rightarrow$ positive", xy=(1.5, 0.179), ha="center", color=INK2, fontsize=7.5); ax.set_ylim(0.175, 0.31)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig_curvature.pdf")); fig.savefig(os.path.join(OUT, "fig_curvature.png"), dpi=150); plt.close(fig)
# ---- Figure 3: running couplings and the W33-link value
B = json.load(open(os.path.join(D, "explore_pass12801_bridge.json")))
MZ = 91.1876; inv0 = B["running_inverse_couplings"]["MZ"]; bY = 5 / 3 * 41 / 10; b2 = -19 / 6; b3 = -7.0
lmu = np.linspace(np.log10(MZ), 19.1, 300); t = np.log(10 ** lmu / MZ)
aY = inv0["aY"] - bY / (2 * np.pi) * t; a2 = inv0["a2"] - b2 / (2 * np.pi) * t; a3 = inv0["a3"] - b3 / (2 * np.pi) * t
fig, ax = plt.subplots(figsize=(3.4, 2.6))
for y, col, lab in ((aY, BLUE, r"$\alpha_Y^{-1}$"), (a2, ORANGE, r"$\alpha_2^{-1}$"), (a3, AQUA, r"$\alpha_3^{-1}$")):
    ax.plot(lmu, y, color=col); i4 = np.searchsorted(lmu, 4.0); ax.text(4.0, y[i4] + 4, lab, color=INK, va="bottom", fontsize=8.5)
mstar = B["matching_scale"]["S40_q0_0.5000"]
ax.axhline(mstar["target_inv_aY"], color=INK2, lw=1, ls="--"); ax.text(6.2, mstar["target_inv_aY"] + 2.5, r"W33 link: $2\pi\cdot 40\cdot(1/2)^2 = 62.8$", color=INK2, fontsize=7.5)
ax.axvline(mstar["log10_mu_GeV"], color=INK2, lw=1, ls=":"); ax.text(mstar["log10_mu_GeV"] - 0.3, 8, r"$\mu_*$", color=INK2, ha="right", fontsize=8)
ax.set_xlabel(r"$\log_{10}(\mu/\mathrm{GeV})$"); ax.set_ylabel("inverse coupling (one loop, SM)"); ax.set_xlim(1.9, 19.6); ax.set_ylim(0, 105)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "fig_bridge.pdf")); fig.savefig(os.path.join(OUT, "fig_bridge.png"), dpi=150); plt.close(fig)
print("figures written to", OUT)
