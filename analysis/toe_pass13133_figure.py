"""Pass 13133 figure + exact line law.  line: chance that a mark crosses x places in time t is
P(Poisson(t) >= x) (x meetings in a row, each waiting one unit on average)."""
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import poisson
from toe_pass13133_cone import net

if __name__ == "__main__":
    R, dt, dx, T, d = net("line", 1000, 2500, 7)
    r = np.abs(dx[..., 0])
    z = (dt > 0.2 * T) & (dt < 0.9 * T) & (r > 0)
    p = poisson.sf(r[z] - 1, dt[z])
    law = []
    for a in np.arange(0.1, 1, 0.1):
        q = np.abs(p - a) < 0.05
        law.append([float(p[q].mean()), float(R[z][q].mean()), int(q.sum())])
        print("law %.2f measured %.2f pairs %d" % tuple(law[-1]))
    fig, ax = plt.subplots(figsize=(6.2, 3.3))
    b = np.linspace(0, 1.8, 46)
    cur = {}
    for side, col in ((50, "#9ec5f4"), (100, "#5598e7"), (200, "#2a78d6"), (400, "#0d366b")):
        R, dt, dx, T, d = net("grid", side, 1500, 5)
        r = np.sqrt((dx**2).sum(-1))
        z = (dt > 0.5 * T) & (r > 0)
        u = r[z] / dt[z]
        v = R[z]
        o = np.sort(u)
        # own light speed: half linked
        cs = np.linspace(1, 3, 401)
        c = cs[np.argmin([(v & (u > c)).sum() + (~v & (u <= c)).sum() for c in cs])]
        k = np.digitize(u / c, b)
        y = [v[k == i].mean() if (k == i).sum() > 20 else np.nan for i in range(1, len(b))]
        cur[side] = [float(c), [float(q) for q in y]]
        ax.plot((b[1:] + b[:-1]) / 2, y, color=col, lw=2, label=f"{side} × {side} places")
    ax.plot([0, 1, 1, 1.8], [1, 1, 0, 0], color="#52514e", lw=1, ls="--", label="exact light rule")
    ax.set_xlabel("distance / (speed of light × time)")
    ax.set_ylabel("share of pairs with influence")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(frameon=False, fontsize=8)
    ax.set_xlim(0, 1.8)
    fig.tight_layout()
    fig.savefig("papers/life/figures/copycone.pdf")
    fig.savefig("papers/life/figures/copycone.png", dpi=140)
    json.dump(dict(line_law=law, curves=cur), open("data/toe_pass13133_figure.json", "w"), indent=1)
