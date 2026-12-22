"""Figures of papers/toe, drawn from committed data only."""
import json, math, os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(H, "..", "..", "research", "flavour_check"); C = ["#257de0", "#f47230", "#00b894"]; T1, T2, GR = "#191919", "#666666", "#e7e7e7"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": T2, "axes.labelcolor": T1, "xtick.color": T2, "ytick.color": T2, "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42})
def couplings():
    cwd = os.getcwd(); os.chdir(F); sys.path.insert(0, "."); import join_couplings as J; os.chdir(cwd)
    x = np.linspace(12, 17, 120); fig, ax = plt.subplots(1, 2, figsize=(6.6, 2.9), sharey=True)
    for a, kw, t in ((ax[0], dict(partners=False, LR=False), "Standard Model only"), (ax[1], {}, "Left-right model with the fitted partners")):
        Y = np.array([J.inv(10**q, **kw) for q in x])
        for i, (n, lk) in enumerate((("$1/\\alpha_Y$", 62.83), ("$1/\\alpha_2$", 46), ("$1/\\alpha_3$", 45))):
            a.plot(x, Y[:, i], color=C[i], lw=2, label=n)
        q = np.interp(-62.83, -Y[:, 0], x)
        for i, lk in enumerate((62.83, 46, 45)): a.plot([q], [lk], marker="os^"[i], ms=7, mfc="white", mec=C[i], mew=1.6, ls="none", zorder=5, clip_on=False)
        a.axvline(q, color=T2, lw=.7, ls=":"); a.set_title(t, fontsize=9, color=T1, loc="left"); a.set_xlabel("$\\log_{10}$(energy / GeV)"); a.grid(axis="y", color=GR, lw=.6); a.set_axisbelow(True); a.set_ylim(20, 80)
    ax[0].set_ylabel("inverse coupling"); h = [plt.Line2D([], [], color=C[i], lw=2, marker="os^"[i], ms=6, mfc="white", mec=C[i], label=n) for i, n in enumerate(("$1/\\alpha_Y$", "$1/\\alpha_2$", "$1/\\alpha_3$"))]
    fig.legend(handles=h, loc="lower center", ncol=3, frameon=False); fig.tight_layout(rect=(0, .08, 1, 1)); fig.savefig(os.path.join(H, "fig_join.pdf")); fig.savefig(os.path.join(H, "fig_join.png"), dpi=130); plt.close(fig)
def step():
    o = json.load(open(os.path.join(F, "nome_test.json"))); p = sorted((r["step"], r["chi2"]) for r in o if r["L"] == 3e16); free = [r for r in o if r["L"] == 3e16 and not r["fixed"]][0]; s, e, c0 = free["step"], free["step_err"], free["chi2"]
    fig, a = plt.subplots(figsize=(4.6, 2.7)); x = np.linspace(6.19, 6.36, 200); a.plot(x, c0 + ((x - s) / e)**2, color=C[0], lw=2, zorder=1); a.plot(*zip(*p), "o", ms=7, color=C[0], mec="white", mew=1.5, zorder=3); a.axvline(2 * math.pi, color=T2, lw=1, ls="--"); a.text(2 * math.pi + .003, 16, "$2\\pi$", color=T1)
    a.set_ylim(0, 17.5); a.set_xlabel("logarithmic step $\\ln(1/\\epsilon)$ of the partner matrix"); a.set_ylabel("$\\chi^2$"); a.grid(axis="y", color=GR, lw=.6); a.set_axisbelow(True); fig.tight_layout(); fig.savefig(os.path.join(H, "fig_step.pdf")); fig.savefig(os.path.join(H, "fig_step.png"), dpi=130); plt.close(fig)
if __name__ == "__main__": couplings(); step()
