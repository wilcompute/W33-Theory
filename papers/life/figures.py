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

d = [r for r in D("toe_pass13118_closed") if r["kind"] == "pantry"]; f, ax = plt.subplots(1, 3, figsize=(8.2, 2.7), gridspec_kw=dict(wspace=.32, width_ratios=[1.35, 1, 1]))
for M, c in zip((50, 100, 200), ("#9cc6f5", A, "#0f3f7a")):
    h = np.array(next(r for r in d if r["pantry"] == M and r["seed"] == 1)["history"]); y = np.convolve(np.pad(h[:, 1], 3, mode="edge"), np.ones(7) / 7, "valid"); ax[0].plot(h[:, 0], 100 * y, color=c, lw=1.7, label=f"pantry {M}")
ax[0].set_xlabel("round"); ax[0].set_ylabel("copiers (% of the soup)"); ax[0].set_ylim(0, 24); ax[0].legend(frameon=False, loc="upper right", fontsize=8)
q = [r for r in d if 0 < r["pantry"] <= 200]; ax[1].scatter([r["pantry"] for r in q], [r["last_alive"] for r in q], s=22, color=A, edgecolor="white", lw=.5, zorder=3); k = np.sum([r["pantry"] * r["last_alive"] for r in q]) / np.sum([r["pantry"]**2 for r in q]); ax[1].plot([0, 215], [0, 215 * k], color=T2, lw=1, ls="--"); ax[1].set_xlabel("size of the pantry"); ax[1].set_ylabel("lifespan (rounds)"); ax[1].set_ylim(0, 2750); ax[1].set_xlim(0, 215)
S0 = (0, 25, 50, 100, 200, 400, 800); ax[2].scatter([S0.index(r["pantry"]) + (r["seed"] - 2) * .12 for r in d], [r["best_skill"] for r in d], s=22, color=A, edgecolor="white", lw=.5, zorder=3); ax[2].set_xticks(range(7), map(str, S0), fontsize=8); ax[2].set_ylim(0, 5.2); ax[2].set_xlabel("size of the pantry"); ax[2].set_ylabel("highest average level")
for a in ax: a.grid(axis="y", color=G, lw=.7); a.set_axisbelow(True)
save(f, "fig_closed")
f, ax = plt.subplots(1, 2, figsize=(7.2, 2.7), gridspec_kw=dict(wspace=.28)); m = (1e-4, 3e-4, 1e-3, 3e-3)
for r in D("toe_pass13118_ladder")["runs"]:
    if r["L"] == 64 and r["islands"] == 1: ax[0].scatter(m.index(r["mutation"]) + (r["seed"] - 2) * .07 + (.14 if r["smooth"] else -.14), np.mean([h[1] for h in r["ladder"][10:]]), s=24, color=B if r["smooth"] else A, marker="s" if r["smooth"] else "o", edgecolor="white", lw=.5, zorder=3)
ax[0].set_xticks(range(4), ["0.01%", "0.03%", "0.1%", "0.3%"]); ax[0].set_xlabel("copying errors"); ax[0].set_ylabel("average level"); ax[0].set_ylim(0, 7); ax[0].legend([plt.Line2D([], [], color=c, marker=k, ls="", ms=5) for c, k in ((A, "o"), (B, "s"))], ["ladder with double steps", "single steps only"], frameon=False, fontsize=8)
for r in D("toe_pass13118_ladder_long"): ax[1].step(np.arange(1, 21) * 600, [h[2] for h in r["ladder"]], where="post", color=A if r["mutation"] < 2e-4 else B, lw=1.4, alpha=.85)
ax[1].set_xlabel("round"); ax[1].set_ylabel("level of the best tenth"); ax[1].set_ylim(0, 16); ax[1].legend([plt.Line2D([], [], color=c, lw=1.6) for c in (A, B)], ["errors 0.01%", "errors 0.03%"], frameon=False, fontsize=8, loc="upper left", ncol=2)
for a in ax: a.grid(axis="y", color=G, lw=.7); a.set_axisbelow(True)
save(f, "fig_ladder")

d = D("toe_pass13120_dice")["competition"]; f, a = plt.subplots(figsize=(5.6, 2.9))
for R, c in zip((1, 3, 10, 30, 100), ("#c9dff9", "#9cc6f5", "#5b9fec", A, "#0f3f7a")): h = np.array(next(r for r in d if r["reserve"] == R and r["advantage"] and r["seed"] == 1)["history"]); a.plot(h[:, 0], 100 * h[:, 2] / (h[:, 1] + h[:, 2]), color=c, lw=1.8, label=f"{R} page" + "s" * (R > 1))
h = np.array(next(r for r in d if r["reserve"] == 100 and not r["advantage"] and r["seed"] == 1)["history"]); a.plot(h[:, 0], 100 * h[:, 2] / (h[:, 1] + h[:, 2]), color=T2, lw=1.2, ls="--", label="no advantage")
a.set_xscale("log"); a.set_xlabel("round (each step to the right is ten times longer)"); a.set_ylabel("share of the better type (%)"); a.set_ylim(0, 80); a.set_xlim(1, 1500); a.legend(frameon=False, fontsize=8, loc="lower right"); a.grid(axis="y", color=G, lw=.7); a.set_axisbelow(True); save(f, "fig_dice")

d = [r for r in D("toe_pass13121_local")["runs"] if r["kind"] == "tasks" and r["wipe"] == .2]; f, ax = plt.subplots(1, 2, figsize=(7.4, 2.6), gridspec_kw=dict(wspace=.28))
for r, c in zip(d, ("#9cc6f5", "#5b9fec", A, "#0f3f7a")): h = np.array(r["history"]); k = h[:, 1] > .03; ax[0].plot(h[k, 0], h[k, 2], color=c, lw=1.6); ax[1].plot(h[:, 0], 100 * h[:, 1], color=c, lw=1.6)
ax[0].set_ylabel("average level (5 = hardest task)"); ax[0].set_ylim(0, 5.3); ax[1].set_ylabel("copiers (% of places)"); ax[1].set_ylim(0, 50)
for a in ax: a.set_xlabel("round"); a.set_xlim(0, 2560); a.grid(axis="y", color=G, lw=.7); a.set_axisbelow(True)
save(f, "fig_near")
# Mobile particle controls for the record experiment.
with open(os.path.join(H, "..", "..", "analysis", "rocky_toe_replays",
                       "record_exchange_dynamics", "mobile.json")) as src:
    mobile = json.load(src)
f, ax = plt.subplots(1, 2, figsize=(7.2, 2.7), gridspec_kw={"wspace": .33})
for row, label, color, style in zip(mobile, ("uncoupled", "same sign", "opposite signs"),
                                    (T2, "#135fa4", "#b94414"), (":", "-", "--")):
    for a, key in zip(ax, ("coincidence", "impurity")):
        a.plot(np.arange(97)/4, row[key], color=color, ls=style, lw=1.55, label=label)
for a, title in zip(ax, ("Probability of sharing a site", "Particle pair impurity")):
    a.set(xlabel="time", xticks=[0, 6, 12, 18, 24], ylim=(-.012, .49), xlim=(0, 24))
    a.set_title(title, fontsize=10, loc="left")
    a.grid(axis="y", color=G, lw=.7)
f.legend(*ax[0].get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(.5, .06),
         ncol=3, frameon=False)
save(f, "fig_motion")
