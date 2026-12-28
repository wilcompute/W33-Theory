"""Figures of papers/life, drawn from stored data."""
import json, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = lambda n: json.load(open(os.path.join(H, "..", "..", "data", n + ".json"))); A, B = "#257de0", "#f47230"; T1, T2, G = "#191919", "#666666", "#e7e7e7"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": T2, "axes.labelcolor": T1, "xtick.color": T2, "ytick.color": T2, "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42})
def save(f, n): f.savefig(os.path.join(H, n + ".pdf"), bbox_inches="tight", metadata={"CreationDate": None}); f.savefig(os.path.join(H, n + ".png"), dpi=130, bbox_inches="tight"); plt.close(f)
d = D("toe_pass13116_task"); f, ax = plt.subplots(1, 2, figsize=(7.2, 2.9), sharey=True); x = np.arange(1, 11) * d["epochs"] / 10
for a, rev, title in ((ax[0], True, "law that never erases"), (ax[1], False, "law that can overwrite")):
    for r in d["runs"]:
        if r["reversible"] == rev:
            for k, c, m in (("task", A, "o"), ("control", B, "s")): a.plot(x, r[k]["copier_mean_level"], color=c, lw=1.4, marker=m, ms=3)
    a.set_title(title, color=T1, fontsize=9.5); a.set_xlabel("round"); a.grid(axis="y", color=G, lw=.7); a.set_axisbelow(True); a.set_ylim(-.1, 5.1)
ax[0].set_ylabel("average level of the copiers"); ax[0].text(560, 4.72, "food for skill", color=T1); ax[0].text(500, .72, "same food, by chance", color=T1)
h = [plt.Line2D([], [], color=c, marker=m, ms=4, lw=1.4) for c, m in ((A, "o"), (B, "s"))]; ax[1].legend(h, ["blank memory for skill", "same amount by chance"], frameon=False, loc="upper right"); save(f, "fig_climb")
d = D("toe_pass13117_race")["runs"]; f, a = plt.subplots(figsize=(4.9, 2.9))
for i, L in enumerate((8, 16, 32)):
    for k, c, m, s in (("task", A, "o", -.12), ("control", B, "s", .12)):
        y = [np.mean([h["mean_steps"] for h in r[k]["history"][5:]]) for r in d if r["L"] == L]; a.scatter(i + s + np.linspace(-.05, .05, len(y)), y, s=30, color=c, marker=m, edgecolor="white", lw=.6, label={"task": "tasks set by other programs", "control": "same food, by chance"}[k] if i == 0 else None, zorder=3)
a.set_xticks(range(3), ["8", "16", "32"]); a.set_xlabel("length of a program (symbols)"); a.set_ylabel("average working steps"); a.set_ylim(0, 6.6); a.set_xlim(-.5, 2.5); a.grid(axis="y", color=G, lw=.7); a.set_axisbelow(True); a.legend(frameon=False, loc="upper left"); save(f, "fig_race")

f = plt.figure(figsize=(6.4, 2.9))
for i in (0, 1):
    a = f.add_subplot(1, 2, i + 1, projection="3d"); a.set_axis_off(); a.set_box_aspect((1, 1, 1), zoom=1.35); a.view_init(18, 30); t = np.linspace(0, 2 * np.pi, 120)
    a.plot(np.cos(t), np.sin(t), 0 * t, color="#bbbbbb", lw=.8); a.plot(0 * t, np.cos(t), np.sin(t), color="#bbbbbb", lw=.8); a.plot(np.cos(t), 0 * t, np.sin(t), color="#bbbbbb", lw=.8); a.plot([0, 0], [0, 0], [-1.15, 1.15], color=T2, lw=.9, ls="--")
    u, p = np.radians(50), np.radians(75); v = np.array([np.sin(u) * np.cos(p), np.sin(u) * np.sin(p), np.cos(u)]); a.quiver(0, 0, 0, *v, color=A, lw=2, arrow_length_ratio=.15)
    if i == 0: a.text(0, 0, 1.25, "north: certainly 0", ha="center", color=T1); a.text(0, 0, -1.42, "south: certainly 1", ha="center", color=T1)
    else: a.plot(np.sin(u) * np.cos(t), np.sin(u) * np.sin(t), np.cos(u) + 0 * t, color=B, lw=1.8); a.text(0, 0, 1.25, "energy axis", ha="center", color=T1); a.text(0, 0, -1.42, "the path of the arrow in time", ha="center", color=T1)
save(f, "fig_globe")
import sys; sys.path.insert(0, os.path.join(H, "..", "..", "analysis"))
from toe_pass13116_weights import chain
from toe_pass13115_beginning import product
from toe_pass13117_evolve import records
E, V, r = chain(6, 0); t = np.linspace(0, 3, 300); R = records(V, E, product(r.uniform(0, np.pi, 12))[0], t / E.std() * 1.5) / np.log(2); f, a = plt.subplots(figsize=(4.9, 2.7))
a.plot(t, 6 - R, color=A, lw=2); a.plot(t, R, color=B, lw=2); a.plot(t, 0 * t + 6, color=T2, lw=1, ls="--"); a.text(3.04, 6 - R[-1], "blank memory", va="center", color=T1); a.text(3.04, R[-1], "records", va="center", color=T1); a.text(3.04, 6, "sum", va="center", color=T1); a.set_xlabel("time since the beginning"); a.set_ylabel("bits"); a.set_ylim(0, 6.4); a.set_xlim(0, 3); a.grid(axis="y", color=G, lw=.7); a.set_xticks([0, 1, 2, 3]); save(f, "fig_budget")
