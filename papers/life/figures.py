"""Figures of papers/life, drawn from stored data."""
import glob, json, os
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
d = D("toe_pass13122_time"); f, ax = plt.subplots(1, 3, figsize=(8.4, 3.0), gridspec_kw=dict(wspace=.36, width_ratios=[1, 1.15, 1.15])); n = 40; r = np.random.default_rng(4); Z = r.random((n + 1, n + 1)) < .06


def longest(a, b):  # one longest chain of events between two corners of the light-cone grid
    F = np.zeros((n + 1, n + 1), int)
    for i in range(a[0], b[0] + 1):
        for j in range(a[1], b[1] + 1): F[i, j] = max(F[i - 1, j] if i > a[0] else 0, F[i, j - 1] if j > a[1] else 0) + Z[i, j]
    i, j = b; c = [b]
    while (i, j) != a:
        if Z[i, j]: c.append((i, j))
        if i > a[0] and (j == a[1] or F[i - 1, j] >= F[i, j - 1]): i -= 1
        else: j -= 1
    return np.array(c + [a])


g = np.argwhere(Z); a = ax[0]; a.scatter(g[:, 0] - g[:, 1], g.sum(1), s=5, color="#b5b5b5", lw=0)
for b, c in (((20, 20), A), ((38, 2), B)): q = longest((0, 0), b); a.plot(q[:, 0] - q[:, 1], q.sum(1), color=c, lw=1.6, marker="o", ms=3.2)
a.plot([0, 40], [0, 40], color=T2, lw=.7, ls="--"); a.plot([0, -40], [0, 40], color=T2, lw=.7, ls="--"); a.set_xlim(-22, 40); a.set_ylim(0, 44); a.set_xticks([]); a.set_yticks([]); a.set_xlabel("place"); a.set_ylabel("steps")
a = ax[1]; v = np.linspace(0, 1, 300); a.plot(v, np.sqrt(1 - v**2), color=T2, lw=1.3, label="Einstein")
for p, c, k, l in ((.003, A, "o", "rare events"), (.3, B, "s", "common events")): q = np.mean([x["speed_and_ticks"] for x in d["dilation"] if x["p"] == p], 0); a.plot(q[:, 0], q[:, 1] / q[0, 1], color=c, marker=k, ls="", ms=5, label=l)
a.set_xlabel("speed (1 = light)"); a.set_ylabel("time that passes"); a.set_ylim(0, 1.06); a.set_xlim(-.03, 1.02); a.legend(frameon=False, fontsize=8, loc="lower left")
a = ax[2]; s = np.linspace(1e-6, 7e-4, 100); a.plot(1e4 * s, np.log(np.cosh(s * 1200)) / s, color=T2, lw=1.3, label="thrown ball")
for p, c, k, l, o in ((.005, A, "o", "rare events", -.06), (.02, B, "s", "common events", .06)):
    for x in (0., 3e-4, 6e-4): q = [y["middle"] for y in d["fall"] if y["a"] == x and y["p"] == p]; a.errorbar(1e4 * x + o, np.mean(q), np.std(q, ddof=1) / np.sqrt(len(q)), color=c, marker=k, ms=5, lw=1.2, label=l if x == 0 else None)
a.set_xticks([0, 3, 6], ["none", "gentle", "steeper"]); a.set_xlabel("slope in the rate of events"); a.set_ylabel("bulge (places)"); a.legend(frameon=False, fontsize=8, loc="upper left")
for a in ax[1:]: a.grid(axis="y", color=G, lw=.7); a.set_axisbelow(True)
save(f, "fig_events")

d = D("toe_pass13122_cliff"); f, a = plt.subplots(figsize=(5.2, 2.8)); w = (.23, .24, .25, .26)
for k, c, m, l, o in (("skilled", A, "o", "evolved founders", 4), ("plain", B, "s", "simple founders", -13)):
    y = [100 * np.mean([r["late_skill"] > 3 for r in d if r["kind"] == k and r["wipe"] == x]) for x in w]; a.plot(range(4), y, color=c, marker=m, lw=1.8, ms=6, label=l)
a.set_xticks(range(4), ["23%", "24%", "25%", "26%"]); a.set_xlabel("places wiped per round"); a.set_ylabel("worlds still skilled (%)"); a.set_ylim(-4, 106); a.legend(frameon=False, fontsize=8, loc="lower left"); a.grid(axis="y", color=G, lw=.7); a.set_axisbelow(True); save(f, "fig_cliff")
d = D("toe_pass13123_space"); f, ax = plt.subplots(1, 3, figsize=(8.6, 2.9), gridspec_kw=dict(wspace=.36)); V = (0., .3, .6, .8); a = ax[0]; a.axhline(1, color=T2, lw=1)
q = [np.mean([r["chain"] for r in d if r["kind"] == "gas" and r["v"] == v]) for v in V]; a.plot(V, np.array(q) / q[0], color=A, marker="o", lw=1.6, ms=5, label="light particles, no grid")
z = np.mean([r["chains"]["axis"] for r in d if r["kind"] == "grid" and r["v"] == 0])
for n, m, l in (("axis", "s", "grid, along an axis"), ("diagonal", "^", "grid, diagonal")): a.plot(V, [np.mean([r["chains"][n] for r in d if r["kind"] == "grid" and r["v"] == v]) / z / np.sqrt(1 - v * v) for v in V], color=B, marker=m, lw=1.2, ms=5, ls="-" if n == "axis" else "--", label=l)
a.set_ylim(-.05, 1.3); a.set_xlabel("speed (1 = light)"); a.set_ylabel("counted / predicted time"); a.legend(frameon=False, fontsize=7.5, loc="lower left")
a = ax[1]; d = D("toe_pass13123_fall")["smooth"]
for s, c, m, l in ((2e-4, B, "s", "gentle slope"), (4e-4, A, "o", "twice the slope")): q = [r for r in d if r["slope"] == s and r["mass"] > .03]; a.axhline(-q[0]["predicted"], color=T2, lw=1); a.plot([r["mass"] for r in q], [-r["fall"] for r in q], color=c, marker=m, ls="", ms=6, label=l)
a.set_xscale("log"); a.set_xticks([.05, .1, .2, .4], ["1", "2", "4", "8"]); a.minorticks_off(); a.set_ylim(0, 100); a.set_xlabel("mass (lightest = 1)"); a.set_ylabel("fall (places)"); a.legend(frameon=False, fontsize=7.5, loc="lower left")
a = ax[2]; d = [r for r in D("toe_pass13123_recycle") if r["kind"] == "tidy"]; C = (.1, .3, .6, .8)
for x, c, k, m, ls, l in ((False, A, 64, "o", "-", "neighbours, private"), (False, A, 1, "^", "--", "neighbours, public"), (True, B, 64, "s", "-", "anywhere")): a.plot([100 * v for v in C], [100 * np.mean([r["tidy"] for r in d if r["mixed"] == x and r["keys"] == k and r["cost"] == v]) for v in C], color=c, marker=m, ls=ls, lw=1.5, ms=5, label=l)
a.set_ylim(-4, 106); a.set_xlabel("cost of tidiness (%)"); a.set_ylabel("tidy copiers (%)"); a.legend(frameon=False, fontsize=7.5, loc="center left", bbox_to_anchor=(0, .4))
for a in ax: a.grid(axis="y", color=G, lw=.7); a.set_axisbelow(True)
save(f, "fig_weight")
d = [r for r in D("toe_pass13124_bend") if r["d"] == 3]; f, ax = plt.subplots(1, 2, figsize=(7.4, 2.8), gridspec_kw=dict(wspace=.32)); a = ax[0]; a.axhline(1, color=T2, lw=1)
for x, c, m, l in ((False, A, "o", "slow down, turn at random"), (True, B, "s", "refracted as in glass")): a.plot([1, .7, .5], [1] + [np.mean([r["meetings"] for r in d if r["slow"] == s and r["refract"] == x]) * s for s in (.7, .5)], color=c, marker=m, lw=1.7, ms=6, label=l)
a.set_xlim(1.03, .47); a.set_ylim(0, 17); a.set_xticks([1, .7, .5]); a.set_xlabel("speed of light in the slow region"); a.set_ylabel("events x speed of light"); a.legend(frameon=False, fontsize=8, loc="upper left")
a = ax[1]; d = D("toe_pass13124_tests")["noise"]; K = sorted({r["predicted"] for r in d}); a.plot([3e-5, 2e-3], [3e-5, 2e-3], color=T2, lw=1); a.plot(K, [np.mean([r["rate"] for r in d if r["predicted"] == k]) for k in K], color=A, marker="o", ls="", ms=6); a.set_xscale("log"); a.set_yscale("log"); a.set_xlabel("calculated rate of loss"); a.set_ylabel("simulated rate of loss")
for a in ax: a.grid(axis="y", color=G, lw=.7); a.set_axisbelow(True)
save(f, "fig_light")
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
q = D("toe_pass13153_orbit_6000_3_9.0"); f, ax = plt.subplots(1, 2, figsize=(7.2, 2.9)); a = ax[0]; t = np.array(q["track"])[:, 0]
a.plot(t, 1000 * np.array(q["track_smooth"]), color=T1, lw=1.4, label="Einstein, smooth space"); a.scatter(t[::2], 1000 * np.array(q["track"])[::2, 1], s=22, color=A, edgecolor="white", lw=.6, zorder=3, label="space of texts")
a.set_xlabel("time (light crosses one text spacing in 1)"); a.set_ylabel("energy in the ripples (thousandths)"); a.legend(frameon=False, loc="upper left"); a = ax[1]; a.axhline(1, color=T1, lw=1.2)
for i, k in enumerate(("800_*_7.0", "3000_[124]_[71][.0]*[0-9]", "6000_3*")):
    y = [json.load(open(z))["ratio"] for z in sorted(glob.glob(os.path.join(H, "..", "..", "data", "toe_pass13153_orbit_" + k + ".json")))]; a.scatter(i + np.linspace(-.18, .18, len(y)) * (len(y) > 1), y, s=30, color=A, edgecolor="white", lw=.6, zorder=3)
a.set_xticks(range(3), ["800", "3000", "6000"]); a.set_xlim(-.5, 2.5); a.set_ylim(0, 1.25); a.set_xlabel("texts on the floor"); a.set_ylabel("energy, Einstein = 1"); [b.grid(axis="y", color=G, lw=.7) or b.set_axisbelow(True) for b in ax]; f.tight_layout(w_pad=2); save(f, "fig_dance")
q = D("toe_pass13154_spiral_3000_4_9.0_1.2"); f, ax = plt.subplots(1, 2, figsize=(7.2, 2.9)); a = ax[0]
for k, c, m, n in (("smooth_", T1, None, "smooth space, same box"), ("texts_", A, "o", "space of texts")):
    z = np.array(q[k + "track"]); r = q["distance"] * z[0, 2] / z[:, 2]; r = np.convolve(np.pad(r, 4, "edge"), np.ones(9) / 9, "valid"); a.plot(z[:, 0], r, color=c, lw=1.4 if m is None else 0, marker=m, ms=3.5, label=n)
a.set_ylim(0, 1.35); a.set_xlabel("time"); a.set_ylabel("size of the orbit"); a.legend(frameon=False, loc="lower left"); a = ax[1]
for n, c, m, l in (("toe_pass13153_light_120_1_0.05_0_pairs", B, "s", "own light only"), ("toe_pass13154_shared_120_1_0.05_0_shared", A, "o", "shared light")):
    z = np.array(D(n)["history"]); a.semilogy(z[:, 0], z[:, 1], color=c, marker=m, ms=3.5, lw=1.4, label=l)
a.set_xlabel("round of blind trials"); a.set_ylabel("unrest"); a.legend(frameon=False, loc="center right"); [b.grid(axis="y", color=G, lw=.7) or b.set_axisbelow(True) for b in ax]; f.tight_layout(w_pad=2); save(f, "fig_letgo")
z = [D(f"toe_pass13155_near_{n}_{k}_9.0_1.2_0.9") for n, k in ((800, 11), (800, 12), (800, 13), (800, 21), (1200, 31), (1200, 32), (1200, 33), (1200, 34), (3000, 1), (3000, 4))]; f, ax = plt.subplots(1, 2, figsize=(7.2, 2.9)); a = ax[0]
for k, c, m, n in (("texts", B, "s", "first calculation"), ("texts_clean", A, "o", "idle push removed")):
    a.plot(range(1, 11), [q[k]["time"] / q["smooth"]["time"] for q in z], color=c, marker=m, ms=5, lw=0, label=n)
a.axhline(1, color=T1, lw=1); a.set_ylim(0.6, 1.25); a.set_xticks(range(1, 11)); a.set_xlabel("random floor"); a.set_ylabel("time to fall / smooth space"); a.legend(frameon=False, loc="upper left", ncol=2, fontsize=8, columnspacing=1, handletextpad=.2); a = ax[1]
for n, c, m, l in (("11_6_own", B, "s", "quiet at own place"), ("11_6_deaf10", A, "o", "deaf to long waves"), ("12_0_whole", T1, None, "no births")):
    r = [q for q in D("toe_pass13155_whole_tidy_1_0.04_" + n)["rows"] if q["t"] < 0.45]; a.plot([q["t"] for q in r], [np.mean(q["power"][:10]) for q in r], color=c, marker=m, ms=4, lw=1.4, label=l)
a.set_xlabel("time"); a.set_ylabel("strength of ten longest waves"); a.legend(frameon=False, loc="upper left", fontsize=8); [b.grid(axis="y", color=G, lw=.7) or b.set_axisbelow(True) for b in ax]; f.tight_layout(w_pad=2); save(f, "fig_memory")
f, ax = plt.subplots(1, 2, figsize=(7.2, 2.9), sharey=True)
for a, z in zip(ax, ((("0_1_0.01_32_6_own", B, "six births, own place", 9),), (("0_1_0.01_32_6_best", A, "six births, whole asked", 9), ("0_1_0.01_32_0_best", T1, "no births", 5)))):
    for n, c, l, m in z:
        q = D("toe_pass13156_grow_" + n + "_1000")["rows"][-1]; a.scatter(q["pitch"], q["power"], s=m, color=c, label=l, lw=0)
    a.set_yscale("log"); a.set_xscale("log"); a.set_xlabel("pitch of the wave"); a.legend(frameon=False, loc="upper left", fontsize=8); a.grid(axis="y", color=G, lw=.7); a.set_axisbelow(True)
ax[0].set_ylim(.2, 3e4); ax[0].set_ylabel("strength (1 = Einstein)"); f.tight_layout(w_pad=2); save(f, "fig_heir")
f, ax = plt.subplots(1, 2, figsize=(7.2, 2.9)); a = ax[0]
for n, c, m, l in (("120_140", T1, "o", "120 texts"), ("240_1", A, "s", "240 texts, first"), ("240_2", B, "^", "240 texts, second")):
    r = [q for q in D("toe_pass13157_near_" + n)["rows"] if q["total"] < 1e9]; a.plot([q["R"] for q in r], [q["total"] for q in r], color=c, marker=m, ms=5, lw=1.4, label=l)
a.set_yscale("log"); a.set_xlabel("newborn knows texts within"); a.set_ylabel("disturbance of the world"); a.legend(frameon=False, fontsize=8); a = ax[1]; q = D("toe_pass13157_strong")["rows"]
z = np.linspace(0, .85, 99); a.plot(z, np.sqrt(1 - z), color=T1, lw=1.2, label="Einstein")
for n, c, m, l in (("match", A, "o", "matter turns the light"), ("hold", B, "^", "matter holds the bend")):
    r = [k for k in q if k["rule"] == n]; a.scatter([k["strength"] for k in r], [k["surface_clock"] for k in r], s=26, color=c, marker=m, label=l, zorder=3)
a.set_xlabel("strength of the star (1 = black hole)"); a.set_ylabel("clock on the surface"); a.legend(frameon=False, fontsize=8, loc=(.42, .16)); a.set_ylim(-.05, 1.05)
[b.grid(axis="y", color=G, lw=.7) or b.set_axisbelow(True) for b in ax]; f.tight_layout(w_pad=2); save(f, "fig_neighbours")
f, ax = plt.subplots(1, 2, figsize=(7.2, 2.7), sharey=True)
for a, r, n in ((ax[0], "None", "knows everything"), (ax[1], "1.4", "knows its neighbours")):
    for w, c, m in ((1, A, "o"), (3, B, "^")):
        q = D(f"toe_pass13158_world_{w}_{r}_0.01_32_6")["rows"][-1]; a.scatter(q["pitch"], q["power"], s=7, color=c, marker=m, lw=0, label=f"world {w}")
    a.axhline(1, color=T1, lw=1); a.set_xscale("log"); a.set_yscale("log"); a.set_ylim(.5, 20); a.set_xlabel("pitch of the wave"); a.set_title(n, fontsize=9, loc="left"); a.legend(frameon=False, fontsize=8, loc="upper left"); a.grid(axis="y", color=G, lw=.7); a.set_axisbelow(True)
ax[0].set_ylabel("loudness (1 = quiet)"); f.tight_layout(w_pad=2); save(f, "fig_gate")
q = D("toe_pass13159_probe")["one_walker"]; f, ax = plt.subplots(1, 2, figsize=(7.2, 2.8)); a = ax[0]; a.plot([-.33, .21], [-.33, .21], color=T1, lw=1)
for k, c, m in (("clock", A, "o"), ("length", B, "^")):
    a.scatter([r["table"] for r in q if r["kind"] == k], [r["phase"] for r in q if r["kind"] == k], s=26, color=c, marker=m, lw=0, zorder=3, label=k + " changed")
a.set_xlabel("Einstein's table"); a.set_ylabel("turn of the light"); a.legend(frameon=False, fontsize=8); a = ax[1]
for n, c, m, l in (("58", B, "^", "older recipe"), ("59", A, "o", "silent births")):
    r = D(f"toe_pass131{n}_small_5_1_0.1_slow")["rows"]; r = [x for x in r if x["texts"] <= 34]; a.plot([x["texts"] for x in r], [x["loudest"] for x in r], color=c, marker=m, ms=4, lw=1.2, label=l)
a.set_yscale("log"); a.set_xlabel("texts in the world"); a.set_ylabel("loudest wave (1 = quiet)"); a.legend(frameon=False, fontsize=8); [b.grid(axis="y", color=G, lw=.7) or b.set_axisbelow(True) for b in ax]; f.tight_layout(w_pad=2); save(f, "fig_weighs")
q = D("toe_pass13160_runaway"); f, ax = plt.subplots(1, 2, figsize=(7.2, 2.8)); a = ax[0]
for b, fc, n in ((True, A, "a wave with wrong mass"), (False, "white", "all masses right")):
    r = [x for x in q if (x["wrong_mass"] > 0) == b]; a.scatter([x["steepest"] for x in r], [max(x["growth"], 0) for x in r], s=30, color=fc, edgecolor=A, lw=1, zorder=3, label=n)
a.axvline(.7, color=T1, ls=":", lw=1.2); a.set_yscale("symlog", linthresh=10); a.set_yticks([0, 10, 100], ["0", "10", "100"]); a.set_ylim(-1, 1500); a.set_xlabel("steepest slope of now (1 = light)"); a.set_ylabel("growth per unit of time"); a.legend(frameon=False, fontsize=8, loc="upper right"); a = ax[1]
q = D("toe_pass13160_balance_600_1"); w = {round(x, 12): y for x, y in q["smooth"]}; r = [(w[round(x, 12)], y) for x, y in q["curve"] if round(x, 12) in w]; r = np.array(r)
z = [r.min(), r.max()]; a.plot(z, z, color=T1, lw=1.2, label="equal"); a.scatter(r[:, 0], r[:, 1], s=9, color=A, lw=0, label="600 texts"); a.set_xlabel("stretch, Einstein"); a.set_ylabel("stretch, world of texts"); a.legend(frameon=False, fontsize=8)
[b.grid(axis="y", color=G, lw=.7) or b.set_axisbelow(True) for b in ax]; f.tight_layout(w_pad=2); save(f, "fig_partner")
q = D("toe_pass13161_price"); f, ax = plt.subplots(1, 2, figsize=(7.2, 2.9)); a = ax[0]
for p, c, m in (("1.1", T2, "s"), ("1.3", B, "^"), ("1.5", "#7a4fb0", "D"), ("2.0", A, "o")):
    r = np.array([x[0] for x in q[p]["price"]], float); r = np.sqrt(r[1:] * r[:-1]); y = np.array(q[p]["pull"]); e = 2 - 2 * float(p)
    a.scatter(r, y, s=26, color=c, marker=m, lw=0, zorder=3); a.plot(r, y[1] * (r / r[1]) ** e, color=c, lw=1.1); a.text(10.6, y[-1], f"p = {float(p):g}", color=T1, fontsize=8, va="center")
a.set_xscale("log"); a.set_yscale("log"); a.set_xlim(2.4, 17); a.set_xticks([3, 5, 10], ["3", "5", "10"]); a.minorticks_off(); a.set_xlabel("distance of the two errors"); a.set_ylabel("pull between them"); a = ax[1]
r = np.array(D("toe_pass13161_decode_500_1")["curve"]); a.plot(r[:, 0], r[:, 5], color=T1, lw=1.2, label="Einstein, smooth closed world"); a.scatter(r[:, 0], r[:, 2], s=26, color=A, lw=0, zorder=3, label="repair, 500 texts"); a.set_xlabel("distance of the two weights"); a.set_ylabel("price"); a.set_ylim(-1.7, 1.1); a.legend(frameon=False, fontsize=8, loc="upper left")
[b.grid(axis="y", color=G, lw=.7) or b.set_axisbelow(True) for b in ax]; f.tight_layout(w_pad=2); save(f, "fig_repair")
f, ax = plt.subplots(1, 3, figsize=(7.4, 2.7))
for a, ts, L, how, title in ((ax[0], ("1.75",) * 3, 16, "line", "little noise: tied"), (ax[1], ("1.5146", "1.50128", "1.5011"), 24, "log", "at the border"), (ax[2], ("1.35",) * 3, 16, "law", "much noise: free")):
    for p, t, c, m in zip("124", ts, (B, A, "#7a4fb0"), ("^", "o", "D")):
        q = D(f"toe_pass13162_pull_{p}_{L}_{t}"); F = np.array(q["F"]); g = np.array(q["green"]); k = np.arange(1 if how == "law" else 2, 7 if L == 16 else 9)
        x = dict(line=k, log=np.log(k), law=-g[k])[how]; s = 1 if how != "law" else np.polyfit(x[1:], F[k][1:], 1)[0]; y = (F[k] - F[k[1]]) / s
        a.scatter(x, y, s=24, color=c, marker=m, lw=0, zorder=3, label=f"p = {p}"); u = np.polyfit(x[1:], y[1:], 1)
        if p == "2": a.plot(x, np.polyval(u, x), color=T1, lw=1)
    a.set_title(title, fontsize=9, color=T1); a.set_xlabel(dict(line="distance", log="distance (log scale)", law="smooth electric law")[how]); a.set_yticks([])
    if how == "log": a.set_xticks(np.log([2, 4, 8]), ["2", "4", "8"])
    if how == "law": a.set_xticks([])
ax[0].set_ylabel("total price"); ax[0].legend(frameon=False, fontsize=8, loc="upper left"); f.tight_layout(w_pad=1.5); save(f, "fig_three")
f, ax = plt.subplots(1, 2, figsize=(7.2, 3)); a = ax[0]; q = D("toe_pass13163_galaxies"); r = np.array(q["curve"]); x = np.array([-12.3, -8.6])
a.plot(x, x, color=T2, lw=1, ls="--"); a.plot([-12.3, -9.9], (np.array([-12.3, -9.9]) + np.log10(1.2e-10)) / 2, color=B, lw=1.6); a.errorbar(r[:, 0], r[:, 1], yerr=r[:, 2], fmt="o", ms=4, color=A, lw=1); a.set_xlabel("pull of visible matter (log, m/s²)"); a.set_ylabel("pull felt by the stars (log)")
a.text(-9.55, -9.95, "Newton", color=T1, fontsize=8); a.text(-11.75, -11.25, "border law", color=T1, fontsize=8); a = ax[1]
for p, c, m in (("1", B, "^"), ("2", A, "o")):
    r = np.array([[u["flow"], u["push"]] for n in glob.glob(os.path.join(H, "..", "..", "data", f"toe_pass13163_flow_{p}_*.json")) for u in json.load(open(n))["rows"]]); r = r[r[:, 0] < 1.4]; a.scatter(r[:, 0], r[:, 1], s=24, color=c, marker=m, lw=0, zorder=3, label=f"p = {p}")
x = np.geomspace(.005, .6, 50); a.plot(x, 1.7925 * np.sqrt(x), color=T1, lw=1.1, label="border theory"); a.set_xscale("log"); a.set_yscale("log"); a.set_xticks([.01, .1, 1], ["0.01", "0.1", "1"]); a.set_yticks([.2, .5, 1, 2], ["0.2", "0.5", "1", "2"]); a.minorticks_off(); a.set_xlabel("flow per link"); a.set_ylabel("push needed"); a.legend(frameon=False, fontsize=8)
[b.grid(axis="y", color=G, lw=.7) or b.set_axisbelow(True) for b in ax]; f.tight_layout(w_pad=2); save(f, "fig_size")
f, ax = plt.subplots(1, 2, figsize=(7.2, 3)); a = ax[0]; q = D("toe_pass13164_pull")["pairs"][0]; a.plot(q["distance"], np.array(q["newton"]) / q["Gm"], color=T1, lw=1.2, label="Newton in a closed box"); a.scatter(q["distance"], np.array(q["energy_change"]) / q["Gm"], s=28, color=A, lw=0, zorder=3, label="size as clock"); a.set_xlabel("distance of the two grains (box = 1)"); a.set_ylabel("energy"); a.legend(frameon=False, fontsize=8, loc="lower right"); a = ax[1]
r = np.array(D("toe_pass13163_galaxies")["curve"]); P = np.array(D("toe_pass13164_sky")["clusters"]["seen"]); x = np.array([-12.3, -8.6]); a.plot(x, x, color=T2, lw=1, ls="--"); a.scatter(P[:, 0], P[:, 1], s=14, color=B, marker="^", lw=0, zorder=3, label="clusters"); a.errorbar(r[:, 0], r[:, 1], yerr=r[:, 2], fmt="o", ms=4, color=A, lw=1, label="galaxies")
for u, z in ((1.2e-10, (-12.3, -9.9)), (2.2e-9, (-11.3, -9))): a.plot(z, (np.array(z) + np.log10(u)) / 2, color=T1, lw=1)
a.set_xlabel("pull of visible matter (log, m/s²)"); a.set_ylabel("pull felt (log)"); a.legend(frameon=False, fontsize=8, loc="upper left"); [b.grid(axis="y", color=G, lw=.7) or b.set_axisbelow(True) for b in ax]; f.tight_layout(w_pad=2); save(f, "fig_many")
d = D("toe_pass13165_localclock")["resolve"]; s = D("toe_pass13165_star"); l = D("toe_pass13165_light"); f, ax = plt.subplots(1, 3, figsize=(9.6, 2.9)); w = [r["spread"] for r in d]
ax[0].loglog(w, [r["formula_at_centre"] for r in d], color=T2, lw=1.4, label="formula"); ax[0].loglog(w, [r["measured"] for r in d], "o", color=A, ms=5, label="computed"); ax[0].legend(frameon=False, fontsize=8); ax[0].set_xlabel("energy spread of the watch"); ax[0].set_ylabel("entanglement left"); ax[0].set_title("a good watch cuts the tie", fontsize=9.5, color=T1)
b = s["balls"][3][:8]; k = range(len(b)); L = 25; g = [sum(1 for x in range(-j, j + 1) for y in range(-j, j + 1) for z in range(-j, j + 1) if abs(x) + abs(y) + abs(z) <= j) for j in k]
ax[1].semilogy(k, b, "o-", color=A, lw=2, ms=5); ax[1].semilogy(k, g, "s-", color=B, lw=2, ms=5); ax[1].text(4.3, 11000, "star growth", color=T1, ha="right"); ax[1].text(5.1, 100, "flat grid", color=T1); ax[1].set_xlabel("steps"); ax[1].set_ylabel("places reached"); ax[1].set_title("star growth is curved", fontsize=9.5, color=T1)
for r in l:
    v = r["waves"][0]; q = v["step2"] or v["step1"]; ax[2].errorbar(r["beta"], q[0], q[1], fmt="o", color=A if r["beta"] > 1.011 else B, ms=5, capsize=2)
ax[2].axhline(l[0]["waves"][0]["massless"], color=T2, ls="--", lw=1); ax[2].axvline(1.011, color=G, lw=1.2, zorder=0); ax[2].set_ylim(0, 2.9); ax[2].text(1.205, .5, "massless light", color=T1, ha="right"); ax[2].text(1.02, 2.6, "border", color=T2); ax[2].set_xlabel("price"); ax[2].set_ylabel("energy of the longest wave"); ax[2].set_title("above the border light is massless", fontsize=9.5, color=T1)
f.tight_layout(); save(f, "fig_whose")
R = [r for p in glob.glob(os.path.join(H, "..", "..", "data", "toe_pass13166_law_faithful_[23][02]_*.json")) for r in json.load(open(p))]; w = D("toe_pass13166_watch"); f, ax = plt.subplots(1, 3, figsize=(9.6, 2.9))
for L, c, m in ((20, B, "s"), (32, A, "o")): q = sorted((r["eps"], r["share"]) for r in R if r["L"] == L); ax[0].plot([a for a, _ in q], [b for _, b in q], m + "-", color=c, ms=5, lw=1.6, label="%d places wide" % L)
ax[0].legend(frameon=False, fontsize=8, loc="lower left"); ax[0].set_ylim(0, 1); ax[0].set_xlabel("rate of exchanges"); ax[0].set_ylabel("share of the leading law"); ax[0].set_title("one law, up to a sharp border", fontsize=9.5, color=T1)
q = [r for p in glob.glob(os.path.join(H, "..", "..", "data", "toe_pass13166_rivals_theirs_*.json")) for r in json.load(open(p))]; n = ["SU(6)xSU(2)", "SO(10)", "SU(3)^3"]; v = [sum(r["family"] == k for r in q) for k in n]
ax[1].barh([2, 1, 0], v, color=[T2, T2, A], height=.55); ax[1].set_yticks([2, 1, 0], ["SU(6)×SU(2)", "SO(10)", "SU(3)³"]); [ax[1].text(a + .2, y, str(a), va="center", color=T1) for a, y in zip(v, (2, 1, 0))]; ax[1].set_xlabel("worlds won, of %d" % len(q)); ax[1].set_title("all 103 laws compete", fontsize=9.5, color=T1)
x = [r["watch_distance"] for r in w["rows"]]; ax[2].plot(x, [abs(r["left"]) * w["T"] / 2 for r in w["rows"]], color=T2, lw=1.4, label="formula"); ax[2].plot(x, [r["entangled_with_watch"] for r in w["rows"]], "o", color=A, ms=5, label="computed"); ax[2].legend(frameon=False, fontsize=8, loc="upper left"); ax[2].set_ylim(0, .03); ax[2].set_xlabel("distance of the watch (box = 1)"); ax[2].set_ylabel("entanglement left"); ax[2].set_title("a watch in place sees no tie", fontsize=9.5, color=T1)
f.tight_layout(); save(f, "fig_law")
f, ax = plt.subplots(1, 3, figsize=(9.6, 2.9)); J = lambda n: json.load(open(os.path.join(H, "..", "..", "data", "toe_pass13167_" + n + ".json")))
for s in ("0", "0.25", "0.5", "1", "2"):
    for r in J(f"mirrors_{s}_0.05"): ax[0].plot(100 * r["s"], 100 * r["alive"], "o", color=B, ms=6, mfc="none")
ax[0].set_xlabel("advantage of living places (%)"); ax[0].set_ylabel("places that allow atoms (%)"); ax[0].set_ylim(-4, 104)
R = [r for n in ("0-0.1", "0.3", "1") for r in J("repair_faithful_" + n)]
for g, c, m in ((0, "0.5", "x"), (.1, A, "o"), (.3, B, "s"), (1, "k", "^")): q = sorted((r["eps"], r["share"]) for r in R if r["g"] == g); ax[1].plot(*zip(*q), m + "-", color=c, ms=5, lw=1.5, label=f"g = {g:g}")
ax[1].set_xlabel("exchanges per step"); ax[1].set_ylabel("share of leading law"); ax[1].legend(frameon=False, fontsize=8, loc=(.7, .15))
S = J("families")["second_order"]
for k, c, m, l in (("SU2", B, "s", "weak force"), ("SU3", A, "o", "colour")): q = [(n, S[f"{k}, {n} families"]["resting_strength"] / S[f"{k}, {n} families"]["needed_to_tie"]) for n in range(1, 6) if S[f"{k}, {n} families"]["resting_strength"]]; ax[2].semilogy(*zip(*q), m + "-", color=c, ms=6, lw=1.5, label=l)
ax[2].axhline(1, color="0.4", ls="--", lw=1); ax[2].set_xticks([1, 2, 3, 4, 5]); ax[2].set_xlim(.7, 5.3); ax[2].set_xlabel("families"); ax[2].set_ylabel("resting strength / tying strength"); ax[2].legend(frameon=False, fontsize=8)
f.tight_layout(); f.savefig(os.path.join(H, "fig_alive.pdf")); f.savefig(os.path.join(H, "fig_alive.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(9.6, 2.9)); G = lambda n: [r for p in glob.glob(os.path.join(H, "..", "..", "data", "toe_pass13168_" + n + ".json")) for r in json.load(open(p))]
for k, c, m, l in (("length", A, "o", "only the length"), ("all", B, "s", "which exchange"), ("none", "0.4", "x", "nothing")):
    q = [r for r in G(f"erase_{k}_*") if r.get("cooled_to") is None]; e = sorted({r["eps"] for r in q}); ax[0].plot(e, [100 * np.mean([r["tetrahedron"] for r in q if r["eps"] == v]) for v in e], m + "-", color=c, ms=6, lw=1.5, label=l)
ax[0].set_xlabel("exchanges per step"); ax[0].set_ylabel("worlds won by the tetrahedron (%)"); ax[0].set_ylim(-4, 104); ax[0].legend(frameon=False, fontsize=8, title="noted:", title_fontsize=8)
for d, c, m in ((3, B, "s"), (4, A, "o")): q = sorted((r["a"], r["round_the_world"]) for r in G(f"scan_2_{d}_1_0.003")); ax[1].plot(*zip(*q), m + "-", color=c, ms=6, lw=1.5, label=f"{d} dimensions")
ax[1].axvline(2, color="0.4", ls=":", lw=1); ax[1].set_xlabel("sharpness a of the rule"); ax[1].set_ylabel("order around the world"); ax[1].legend(frameon=False, fontsize=8)
for s, c, m in ((.5, "0.4", "x"), (1, A, "o"), (2, B, "s")): q = sorted((r["places"], 100 * r["grew"] / r["tries"]) for r in G("seed_*") if r["s"] == s); ax[2].semilogx(*zip(*q), m + "-", color=c, ms=6, lw=1.5, label=f"+{100 * s:g} %")
ax[2].set_xlabel("places in the first patch"); ax[2].set_ylabel("patches that grew (%)"); ax[2].legend(frameon=False, fontsize=8, title="advantage", title_fontsize=8)
f.tight_layout(); f.savefig(os.path.join(H, "fig_forget.pdf")); f.savefig(os.path.join(H, "fig_forget.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(9.6, 2.9)); G = lambda n: [r for p in sorted(glob.glob(os.path.join(H, "..", "..", "data", "toe_pass13169_" + n + ".json"))) for r in json.load(open(p))]
for n, c, m, l in (("once_2_4_*_w2", A, "o", "4 dim., 2 witnesses"), ("once_2_3_*_w2", B, "s", "3 dim., 2 witnesses"), ("once_2_3_*_w3", "0.3", "^", "3 dim., 3 witnesses")): q = sorted((1000 * r["eps"], r["around"]) for r in G(n)); ax[0].semilogx(*zip(*q), m + "-", color=c, ms=6, lw=1.5, label=l)
ax[0].set_xlabel("faults per 1000 steps"); ax[0].set_ylabel("order around the world"); ax[0].set_ylim(-.03, 1.05); ax[0].legend(frameon=False, fontsize=7.5, loc=(.02, .28))
for w, c, m in ((2, B, "s"), (3, "0.3", "^"), (4, A, "o")):
    q = {}
    for r in G(f"light_U1_4_*_w{w}"): q.setdefault(r["sharp"], []).append(r["around"])
    ax[1].semilogx(*zip(*sorted((k, np.mean(v)) for k, v in q.items())), m + "-", color=c, ms=6, lw=1.5, label=f"{w} witnesses")
ax[1].set_xlabel("sharpness of a witness"); ax[1].set_ylabel("order of the field of light"); ax[1].set_ylim(-.03, 1.05); ax[1].legend(frameon=False, fontsize=7.5, loc=(.6, .22))
W = [("one\npackage", [r for r in G("world_0.5_length_*") if not r.get("apart")]), ("asked\napart", G("world_0.5_length_*_apart")), ("apart, way\nnoted", G("world_0.5_all_*_apart"))]
for i, (l, q) in enumerate(W):
    b = 0
    for F, c in (("SU(3)^3", A), ("SU(6)xSU(2)", B), ("SO(10)", "0.7")):
        for t, h in (("A2+A1", None), ("A3", "////")):
            k = sum(r["big_law"] == F and r["small_law"] == t for r in q)
            if k: ax[2].bar(i, k, bottom=b, color=c, hatch=h, edgecolor="white", width=.65); b += k
ax[2].set_xticks(range(3)); ax[2].set_xticklabels([l for l, _ in W], fontsize=8); ax[2].set_ylabel("worlds"); ax[2].set_ylim(0, 17)
ax[2].legend(handles=[plt.Rectangle((0, 0), 1, 1, color=c, label=l) for l, c in (("$SU(3)^3$", A), ("$SU(6)xSU(2)$", B), ("$SO(10)$", "0.7"))], frameon=False, fontsize=7.5, ncol=2)
f.tight_layout(); f.savefig(os.path.join(H, "fig_tree.pdf")); f.savefig(os.path.join(H, "fig_tree.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(9.6, 2.9)); G = lambda n: [r for p in sorted(glob.glob(os.path.join(H, "..", "..", "data", "toe_pass13170_" + n + ".json"))) for r in json.load(open(p))]
R = json.load(open(os.path.join(H, "..", "..", "data", "toe_pass13170_five.json")))["rows"]
for k, c, m, l in (("far", A, "o", "pentagram's rule"), ("near", B, "s", "ordinary swaps")): q = [(r["places"], r["lowest"]) for r in R if r["rule"] == k]; ax[0].plot(*zip(*q), m + "-", color=c, ms=6, lw=1.5, label=l)
ax[0].axhline(0, color="0.4", ls="--", lw=1); ax[0].annotate("$E_6$", (5, 0), (5.1, .25), fontsize=9); ax[0].annotate("$SU(3)^3$", (4, 1), (4.1, 1.1), fontsize=9); ax[0].set_xlabel("places"); ax[0].set_ylabel("lowest number of the table"); ax[0].legend(frameon=False, fontsize=8, loc="lower left")
for w, c, m in ((2, B, "s"), (4, A, "o")): q = [(100 * r["exactly_closed"], r["around"]) for r in G("pieces_*") if r["witnesses"] == w and (w == 2 or r["N"] >= 12)]; ax[1].plot(*zip(*q), m, color=c, ms=6, mfc="none", label=f"{w} witnesses")
ax[1].set_xlabel("loops exactly closed (%)"); ax[1].set_ylabel("order around the world"); ax[1].set_ylim(-.03, 1.08); ax[1].text(20, .83, "alive", fontsize=9); ax[1].text(76, .9, "frozen", fontsize=9); ax[1].text(52, .06, "lost", fontsize=9); ax[1].legend(frameon=False, fontsize=8, loc="center right")
t = np.linspace(0, 14.2, 50); L = lambda a, b: a - b * t * np.log(10) / 2 / np.pi; a1, a2, a3 = L(59.02, 4.1), L(29.57, -19 / 6), L(8.475, -7)
for y, c, l, ls in (((5 * a1 - a2) / 4, "0.4", "third force", "-"), (a2, B, "weak force", "-"), (a3, A, "colour", "-")): ax[2].plot(t + 1.96, y, ls, color=c, lw=1.8, label=l)
ax[2].set_xlabel("energy, log$_{10}$ (GeV)"); ax[2].set_ylabel("1 / strength"); ax[2].legend(frameon=False, fontsize=8)
f.tight_layout(); f.savefig(os.path.join(H, "fig_five.pdf")); f.savefig(os.path.join(H, "fig_five.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(9.6, 2.9)); O = lambda n: json.load(open(os.path.join(H, "..", "..", "data", "toe_pass13171_" + n + ".json")))
R = O("square")["five"]; x = [r["places"] for r in R]
ax[0].plot(x, [r["lowest_of_mirrors"] for r in R], "o-", color=A, label="lowest number of mirrors"); ax[0].plot(x, [r["anomaly_places_plus_pairs"] for r in R], "s-", color=B, label="cubes left over"); ax[0].axhline(0, color="0.4", ls="--", lw=1); ax[0].set_xlabel("places"); ax[0].legend(frameon=False, fontsize=8, loc="upper center"); ax[0].set_ylim(-3.3, 5.2)
R = [r for r in O("strength")["rows"] if r["kind"] == "partners"]; ax[1].plot([r["log10_MS"] for r in R], [r["colour"] for r in R], "o-", color=A); ax[1].axhspan(.116, .120, color=B, alpha=.3, lw=0); ax[1].text(6.2, .1225, "measured", fontsize=9); ax[1].set_xlabel("mass of the partners, log$_{10}$ (GeV)"); ax[1].set_ylabel("colour strength needed")
for N, b, c, m, l in ((4, 1.2, "0.6", "^", "4 values"), (5, 1.2, "0.25", "v", "5 values"), (6, 1.2, B, "s", "6 values"), (12, 1.2, A, "o", "12 values"), (12, .8, A, "x", "12, disordered")):
    r = O(f"onefield_quantum_{N}_{b:g}_8_1"); ax[2].errorbar(range(1, 5), r["difference"], r["difference_err"], fmt=m + ("--" if b < 1 else "-"), color=c, ms=5, lw=1.4, label=l)
ax[2].set_xlabel("waves around the grid"); ax[2].set_ylabel("across minus along"); ax[2].set_ylim(-.03, 1.02); ax[2].set_xticks(range(1, 5)); ax[2].legend(frameon=False, fontsize=7.5, ncol=2, loc="upper center")
f.tight_layout(); f.savefig(os.path.join(H, "fig_square.pdf")); f.savefig(os.path.join(H, "fig_square.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(9.6, 2.9)); O = lambda n: json.load(open(os.path.join(H, "..", "..", "data", "toe_pass13172_" + n + ".json")))
R = O("sixteenth")["rows"]; x = [r["places"] for r in R]
ax[0].plot(x, [np.log10(1 + abs(int(r["linear"]) - int(r["composite"]))) for r in R], "o-", color=A, label="sums"); ax[0].plot(x, [np.log10(1 + abs(int(r["cubic"]) - int(r["composite"]) ** 3)) for r in R], "s-", color=B, label="sums of cubes"); ax[0].set_xlabel("places"); ax[0].set_ylabel("family minus composite (log)"); ax[0].legend(frameon=False, fontsize=8, loc="upper center"); ax[0].set_ylim(-.1, 3.4)
b = 0
for w, c, l in ((9, "0.35", "common law 9"), (27, A, "copy 27"), (27, A, "copy 27"), (27, A, "copy 27"), (12, B, "12"), (12, B, "12"), (12, B, "12")): ax[1].barh(b, w, color=c, height=.75); ax[1].text(w + .6, b, l, va="center", fontsize=8); b -= 1
ax[1].set_yticks([]); ax[1].set_xlim(0, 38); ax[1].set_xlabel("mirrors")
q = {r["L"]: r["per_place"] for r in O("partners")["ring"]}; q.update({n: O(f"ring_{n}")["per_place"] for n in (13, 14, 15, 16)})
for k, c, m, l in ((2, A, "o", "5, 8, 11, 14"), (0, B, "s", "3, 6, 9, 12, 15"), (1, "0.4", "^", "7, 10, 13, 16")): z = [(n, e) for n, e in sorted(q.items()) if n % 3 == k and e > 1e-9]; ax[2].loglog(*zip(*z), m + "-", color=c, ms=5, label=l)
ax[2].loglog([4, 16], [.19, .19 / 16], color="0.7", ls="--", lw=1); ax[2].set_xlabel("places on the ring"); ax[2].set_ylabel("lowest energy per place"); ax[2].set_xticks([3, 5, 8, 16]); ax[2].set_xticklabels(["3", "5", "8", "16"]); ax[2].minorticks_off(); ax[2].legend(frameon=False, fontsize=7.5, loc="lower left")
f.tight_layout(); f.savefig(os.path.join(H, "fig_sixteen.pdf")); f.savefig(os.path.join(H, "fig_sixteen.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(9.6, 2.9)); G = lambda n: [json.load(open(p)) for p in sorted(glob.glob(os.path.join(H, "..", "..", "data", "toe_pass13173_" + n + ".json")))]
for st, mk, fc in (("cold", "o-", A), ("hot", "o", "none")):
    q = {}
    for r in G("repair_square_2_6_*_" + st + "_*"): q.setdefault(r["T"], []).append(100 * r["closed"])
    ax[0].plot(*zip(*sorted((t, np.mean(v)) for t, v in q.items())), mk, color=A, mfc=fc, ms=7 if st == "hot" else 4, label="start with law" if st == "cold" else "start without law")
ax[0].set_xlabel("heat"); ax[0].set_ylabel("loops closed (%)"); ax[0].legend(frameon=False, fontsize=8)
R = G("break")[0]
for g, c, l in ((0.1, "0.5", "way alone: 0.1"), (1.0, B, "way alone: 1"), (2.0, A, "way alone: 2")): ax[1].plot(*zip(*[(r["L"], r["per_place"]) for r in R if r["kind"] == "alone" and r["g"] == g]), "o-", color=c, ms=5, label=l)
ax[1].set_xlabel("places on the ring"); ax[1].set_ylabel("lowest energy per place"); ax[1].set_ylim(-.1, 2.9); ax[1].legend(frameon=False, fontsize=8, loc=(.35, .3))
h = sorted(next(r for r in G("second")[0] if r["copies"] == 3 and r["carriers"] == 0 and r["size"] == 1.0)["heights"], key=lambda v: max(v) - min(v))
for i, v in enumerate(h):
    for o, q in enumerate(v): ax[2].plot([i - .3, i + .3], [q + .018 * (o - 1)] * 2, color=(A, B, B)[i], lw=2.2)
ax[2].set_xticks(range(3)); ax[2].set_xticklabels(["whole", "2+1", "2+1"]); ax[2].set_ylabel("height"); ax[2].set_xlabel("the three parts of $SU(3)^3$")
f.tight_layout(); f.savefig(os.path.join(H, "fig_families.pdf")); f.savefig(os.path.join(H, "fig_families.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(9.6, 2.9)); O = lambda n: json.load(open(os.path.join(H, "..", "..", "data", "toe_pass13174_" + n + ".json")))
q = O("rank")["two_same_kind"]; ax[0].bar([0, 1], [q["SU(3) x SU(2) + 1 charges"], q["SU(3) + 2 charges"]], color=[A, "0.6"], width=.6); ax[0].set_xticks([0, 1]); ax[0].set_xticklabels(["$SU(3)xSU(2)xU(1)$", "$SU(3)$,\ntwo charges"], fontsize=8); ax[0].set_ylabel("pairs of arrows (of 36)"); ax[0].set_ylim(0, 22)
for i, r in enumerate(O("neutrino")["cases"]): ax[1].bar(i, max(100 * r["both_large"], .01), color=(A, "0.6", "0.6")[i], width=.6)
ax[1].set_yscale("log"); ax[1].set_ylim(.004, 200); ax[1].set_xticks(range(3)); ax[1].set_xticklabels(["both\nfollow", "only heavy\nfollow", "only light\nfollow"], fontsize=8); ax[1].set_ylabel("two large angles (%)")
for (s, r), c in zip(O("height")["sea"].items(), ("0.7", "0.45", B, A)): ax[2].plot(range(3), [100 * (1 - r[k] / r["equal"]) for k in ("equal", "two", "one")], "o-", color=c, ms=5, label="size " + s)
ax[2].set_xticks(range(3)); ax[2].set_xticklabels(["three equal", "two", "one"], fontsize=8); ax[2].set_ylabel("energy above equal case (%)"); ax[2].legend(frameon=False, fontsize=8)
f.tight_layout(); f.savefig(os.path.join(H, "fig_heights.pdf")); f.savefig(os.path.join(H, "fig_heights.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(9.6, 2.9)); D5 = os.path.join(H, "..", "..", "data"); O = lambda n: json.load(open(os.path.join(D5, "toe_pass13175_" + n + ".json"))); R = [json.load(open(p)) for p in glob.glob(os.path.join(D5, "toe_pass13175_moving_1.2_*_6_*.json"))]
z = sorted((r["K"], r["family_order"], r["closed"]) for r in R if r["start"] == "cold"); ax[0].plot([q[0] for q in z], [q[1] for q in z], "o-", color=A, ms=5, label="families locked"); ax[0].plot([q[0] for q in z], [q[2] for q in z], "s--", color=B, ms=4, label="loops closed"); z = sorted((r["K"], r["family_order"]) for r in R if r["start"] == "hot"); ax[0].plot(*zip(*z), "o", color=A, mfc="none", ms=8, label="locked, hot start"); ax[0].set_xlabel("strength of hopping"); ax[0].set_ylim(-.03, 1.08); ax[0].legend(frameon=False, fontsize=7.5, loc="center left")
q = O("masses")["equal"]; n = ["ct", "ut", "sb", "db", "etau", "us", "cb", "ub"]
for i, k in enumerate(n): ax[1].plot([i, i], [q[k]["range"][0], q[k]["range"][2]], color="0.7", lw=6, solid_capstyle="butt"); ax[1].plot(i, q[k]["measured"], "o", color=B if k in ("ut", "etau", "cb", "db") else A, ms=5)
ax[1].set_yscale("log"); ax[1].set_xticks(range(8)); ax[1].set_xticklabels(["c/t", "u/t", "s/b", "d/b", r"e/$\tau$", "1-2", "2-3", "1-3"], fontsize=7.5); ax[1].set_ylabel("mass ratio or mixing")
q = O("stabil")["three"]; e0 = q[0]["energy"]["1.0"]
for i, r in enumerate(q): ax[2].bar(i, 100 * (r["energy"]["1.0"] / e0 - 1) + .06, color=A if r["left"] == 12 else "0.65", width=.65)
ax[2].set_xticks(range(7)); ax[2].set_xticklabels(["left-\nright", "ours"] + ["no\nweak" if r["left"] in (10, 9) else "no\nlight" for r in q[2:]], fontsize=7); ax[2].set_ylabel("energy above lowest (%)")
f.tight_layout(); f.savefig(os.path.join(H, "fig_heavy.pdf")); f.savefig(os.path.join(H, "fig_heavy.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(10.4, 3.1), gridspec_kw=dict(width_ratios=[1.7, 1, 1])); D6 = os.path.join(H, "..", "..", "data"); q = json.load(open(os.path.join(D6, "toe_pass13176_depth2.json"))); t = q["best"]["table"]; n = ["ut", "ct", "db", "sb", "bt", "etau", "mutau", "taub", "us", "cb", "ub", "t12", "t23", "s13", "gap"]
for i, k in enumerate(n): ax[0].plot([i, i], [t[k][0], t[k][2]], color="0.7", lw=6, solid_capstyle="butt"); ax[0].plot(i, t[k][3], "o", color=A, ms=5)
ax[0].set_yscale("log"); ax[0].set_xticks(range(15)); ax[0].set_xticklabels(["u/t", "c/t", "d/b", "s/b", "b/t", r"e/$\tau$", r"$\mu/\tau$", r"$\tau$/b", "q12", "q23", "q13", r"$\nu$12", r"$\nu$23", r"$\nu$13", "gaps"], fontsize=7, rotation=45); ax[0].set_ylabel("ratio or mixing")
g = [r for r in q["grid"] if r["n"] == [2, 1, 0]]; ax[1].axvspan(3.8, 5.1, color="0.9", lw=0); ax[1].plot([r["s"] for r in g], [r["chi2"] for r in g], "o-", color=A, ms=5); ax[1].set_xlabel("distance of heights (steps)"); ax[1].set_ylabel("misfit"); ax[1].set_ylim(0, 68); ax[1].text(4.45, 8, "needed without\npartners", ha="center", fontsize=7)
R = [json.load(open(p)) for p in glob.glob(os.path.join(D6, "toe_pass13176_su3_5.7_*.json"))]
for L, c in ((4, B), (6, A)): z = sorted((r["K"], r["order"]) for r in R if r["L"] == L and r["start"] == "cold" and r["K"] <= 2); ax[2].plot(*zip(*z), "o-", color=c, ms=5, label="side %d" % L)
ax[2].plot(*zip(*[(r["K"], r["order"]) for r in R if r["start"] == "hot"]), "o", color=A, mfc="none", ms=10, label="side 6, disordered start"); ax[2].set_xlabel("strength of hopping"); ax[2].set_ylabel("order between families"); ax[2].legend(frameon=False, fontsize=7.5)
f.tight_layout(); f.savefig(os.path.join(H, "fig_depth.pdf")); f.savefig(os.path.join(H, "fig_depth.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(9.8, 3.1)); D7 = os.path.join(H, "..", "..", "data"); J7 = lambda n: json.load(open(os.path.join(D7, "toe_pass13177_" + n + ".json"))); P = [(0, 1), (-1.05, -.35), (.95, -.5), (.25, .05)]; h = (0, -1.25)
for i in range(4):
    for j in range(i): ax[0].plot(*zip(P[i], P[j]), color=A, lw=2)
    ax[0].plot(*zip(P[i], h), color=B, lw=1.6, ls="--")
ax[0].plot(*zip(*P), "o", color="k", ms=7); ax[0].plot(*h, "o", color=B, ms=10); ax[0].text(.12, -1.33, "centre, one tick later", fontsize=8); ax[0].axis("off"); ax[0].set_xlim(-1.2, 1.5)
q = J7("history"); r = J7("regulated"); v = [q["five places, equal L18"]["explained"], q["unequal L18"]["explained"], r[2]["explained"]]; ax[1].bar(range(3), [100 * x for x in v], color=[A, A, "0.65"], width=.6); ax[1].set_xticks(range(3)); ax[1].set_xticklabels(["trees,\nequal", "trees,\nunequal", "test with\nknown answer"], fontsize=8); ax[1].set_ylabel("share of Einstein's table (%)"); ax[1].set_ylim(0, 105)
for o in J7("split")["runs"]:
    if o["sea"] == 0 and o["al"] > 0: ax[2].plot(o["x"], o["al"], "o" if o["left"] == [12] else "x", color=A if o["left"] == [12] else "0.5", ms=8)
ax[2].set_yscale("log"); ax[2].set_xlabel("weight of family sharing"); ax[2].set_ylabel("weight of a side standing alone"); ax[2].plot([], [], "o", color=A, label="our law"); ax[2].plot([], [], "x", color="0.5", label="other law"); ax[2].set_ylim(.03, 2.6); ax[2].legend(frameon=False, fontsize=8, loc="upper left", ncol=2)
f.tight_layout(); f.savefig(os.path.join(H, "fig_fiveplaces.pdf")); f.savefig(os.path.join(H, "fig_fiveplaces.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(9.8, 3.1)); D8 = os.path.join(H, "..", "..", "data"); J8 = lambda n: json.load(open(os.path.join(D8, "toe_pass13178_" + n + ".json"))); W = J8("walk")["rows"]; nm = sorted({r["space"] for r in W}, key=lambda n: next(r["R"] for r in W if r["space"] == n)); val = lambda n, t: next(r["measured"] for r in W if r["space"] == n and r["t"] == t)
ax[0].plot([0, 25], [0, -25], color="0.6", lw=2, label="Einstein"); ax[0].plot([next(r["R"] for r in W if r["space"] == n) for n in nm], [2 * val(n, .01) - val(n, .02) for n in nm], "o", color=A, ms=7, label="seven closed worlds"); ax[0].set_xlabel("curvature"); ax[0].set_ylabel("curvature part of tree count"); ax[0].legend(frameon=False, fontsize=8)
G = [(r["t"], r["explained"]) for r in J8("grid") if (r["L"], r["t"], r["masses"]) in ((12, .01, 2), (12, 1., 8), (16, 2., 16))] + [(J8(n)["t"], J8(n)["explained"]) for n in ("long_18_4_30", "long_18_6_40", "long_18_8_50")]; ax[1].plot([g[0] for g in G], [100 * g[1] for g in G], "o-", color=A, ms=6); ax[1].set_ylim(0, 105); ax[1].set_xlabel("duration of the walk"); ax[1].set_ylabel("share of Einstein's table (%)")
K = [r for r in J8("keep") if r["al"] > 0]; lab = {15: "left-right", 12: "ours", 11: "smaller"}
for i, cap in enumerate((1., .5, 1 / 3)): R = [r for r in K if abs(r["cap"] - cap) < 1e-9]; assert all(len(r["left"]) == 1 for r in R); ax[2].bar(i, sum(r["hits"] for r in R), color=A if R[0]["left"] == [12] else "0.65", width=.6); ax[2].text(i, sum(r["hits"] for r in R) + 2, lab[R[0]["left"][0]], ha="center", fontsize=8.5)
ax[2].set_xticks(range(3)); ax[2].set_xticklabels(["no loss", "loss of\none family", "shared\nby all"], fontsize=8.5); ax[2].set_ylabel("runs ending at the lowest state"); ax[2].set_ylim(0, 92)
f.tight_layout(); f.savefig(os.path.join(H, "fig_walk.pdf")); f.savefig(os.path.join(H, "fig_walk.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(9.8, 3.1)); J9 = lambda n: json.load(open(os.path.join(D8, "toe_pass13179_" + n + ".json"))); g9 = J9("law")[-1]["ground"]; nm9 = {"(12, 0, 0)": 1, "(6, 6, 0)": 2, "(4, 4, 4)": 3}; key = ["1/2,9", "3/2,1", "3/2,9", "2,9", "3,18", "6,60"]; fam = [nm9[g9[k]["state"][0].split("), (")[-1].join(["(", ""]).replace("))", ")")] for k in key]
ax[0].bar(range(6), fam, color=[A if x == 2 else "0.65" for x in fam], width=.6); ax[0].set_xticks(range(6)); ax[0].set_xticklabels([k.replace(",", "\n") for k in key], fontsize=8.5); ax[0].set_yticks([1, 2, 3]); ax[0].set_ylabel("families sharing the record"); ax[0].set_xlabel("pair dislike (top), triple dislike (bottom)", fontsize=8.5)
c9 = J9("cool"); S9 = [(.5, 9.), (2., 1.), (2., 20.)]
for i, (a9, b9) in enumerate(S9):
    for j, K9 in enumerate((0., .3)): q9 = [r for r in c9 if r["ga"] == a9 and r["ka"] == b9 and r["pull"] == K9]; ax[1].bar(i + (j - .5) * .38, 100 * np.mean([r["left"] + r["right"] for r in q9]), width=.34, color=[A, "0.65"][j], label=["no pull", "with pull"][j] if i == 0 else None)
ax[1].set_xticks(range(3)); ax[1].set_xticklabels(["one\nfamily", "three\nfamilies", "two\nfamilies"], fontsize=8.5); ax[1].set_ylabel("points with our law or its mirror (%)"); ax[1].legend(frameon=False, fontsize=8, loc="upper left")
n9 = J9("neutrino")
for i, k in enumerate(("heights 1:16", "heights 1:8", "equal heights")): q9 = n9[k]["given_data"]["splitting_before_rescale"]; ax[2].plot([i, i], [q9[0], q9[2]], color=A, lw=3); ax[2].plot(i, q9[1], "o", color=A, ms=8)
ax[2].axhline(.0501, color="0.4", lw=1.2); ax[2].text(2.35, .06, "measured", ha="right", fontsize=8.5); ax[2].set_yscale("log"); ax[2].set_xlim(-.5, 2.5); ax[2].set_xticks(range(3)); ax[2].set_xticklabels(["16 to 1", "8 to 1", "equal"]); ax[2].set_xlabel("the two heights"); ax[2].set_ylabel("larger neutrino mass step (eV)")
f.tight_layout(); f.savefig(os.path.join(H, "fig_copies.pdf")); f.savefig(os.path.join(H, "fig_copies.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(9.8, 3.1)); J10 = lambda n: json.load(open(os.path.join(D8, "toe_pass13180_" + n + ".json"))); x10 = np.linspace(0, 2.5, 501)
def occ(x):
    if x < 2 / 3: return [1 / 3 + x / 2, 1 / 3, 1 / 3 - x / 2]
    return [.5 + x / 4, .5 - x / 4, 0] if x < 2 else [1, 0, 0]
O10 = np.array([occ(x) for x in x10]); ax[0].axvspan(2 / 3, 2, color=A, alpha=.15, lw=0)
for i, (ls, nm) in enumerate((("-", "top step"), ("--", "middle"), (":", "bottom"))): ax[0].plot(x10, O10[:, i], ls, color=A if i < 2 else "0.4", lw=2, label=nm)
ax[0].set_xlabel("price per step / repulsion"); ax[0].set_ylabel("share of the crowd"); ax[0].legend(frameon=False, fontsize=8, loc="center right"); ax[0].set_ylim(-.02, 1.05)
n10 = J10("neutrino"); ks = [k for k in n10 if float(k) < 1.9]
for k in ks: q = n10[k]["splitting_given_mixing"]; ax[1].plot([float(k)] * 2, [q[0], q[2]], color=A, lw=3); ax[1].plot(float(k), q[1], "o", color=A, ms=7)
ax[1].axhline(.0501, color="0.4", lw=1.2); ax[1].text(1.95, .041, "measured", ha="right", va="top", fontsize=8.5); ax[1].set_yscale("log"); ax[1].set_xlabel("price per step / repulsion"); ax[1].set_ylabel("larger neutrino mass step (eV)")
c10 = J10("code"); b10 = [100 * c10[k]["unseen"] / c10[k]["faults"] for k in ("forces only", "forces and heights")]; ax[2].bar([0, 1], b10, width=.5, color=["0.65", A]); ax[2].set_xticks([0, 1]); ax[2].set_xticklabels(["forces\nonly", "forces and\nheights"]); ax[2].set_ylabel("single faults not noticed (%)"); ax[2].set_ylim(0, 30)
for i, v in enumerate(b10): ax[2].text(i, v + .8, "%g" % v, ha="center", fontsize=9)
f.tight_layout(); f.savefig(os.path.join(H, "fig_staircase.pdf")); f.savefig(os.path.join(H, "fig_staircase.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(9.8, 3.1)); J11 = lambda n: json.load(open(os.path.join(D8, "toe_pass13181_" + n + ".json"))); x11 = np.linspace(0, 1, 401)
def occ11(d):
    if d < 1 / 3: n = 3 * (1 - d); return [(n / 3 + 2 * d) / n, 1 / 3, (n / 3 - 2 * d) / n]
    n = 6 / 5 * (2 - d); return [(n / 2 + d) / n, (n / 2 - d) / n, 0] if d < .75 else [1, 0, 0]
O11 = np.array([occ11(d) for d in x11]); ax[0].axvspan(1 / 3, .75, color=A, alpha=.15, lw=0); q11 = J11("force")["free_amplitude"]
for i, (ls, nm) in enumerate((("-", "top step"), ("--", "middle"), (":", "bottom"))): c11 = A if i < 2 else "0.4"; ax[0].plot(x11, O11[:, i], ls, color=c11, lw=2, label=nm); ax[0].plot([float(k) for k in q11], [v["occupied"][i] for v in q11.values()], "o", color=c11, ms=4.5)
ax[0].set_xlabel("step / gain of the top family"); ax[0].set_ylabel("share of the crowd"); ax[0].set_ylim(-.03, 1.06); ax[0].legend(frameon=False, fontsize=8, loc="center right")
r11 = J11("repair")
for kd, mf, nm in (("value", A, "number"), ("phase", "white", "phase")):
    for LL, mk in ((4, "v"), (8, "o")): z = [r for r in r11 if r["kind"] == kd and r["L"] == LL]; ax[1].plot([r["T"] for r in z], [100 * r["kept"] for r in z], mk + "-", color=A if kd == "value" else "0.4", mfc=mf, ms=6, lw=1.3, label="%s, slab %d" % (nm, LL))
ax[1].set_xlabel("temperature (cost of one broken check)"); ax[1].set_ylabel("runs that kept it (%)"); ax[1].legend(frameon=False, fontsize=8, loc="center left"); ax[1].set_ylim(-5, 108)
w11 = J11("wallforce")["walls"]; b11 = [min(z["wall"] for z in w11 if z["links"] == "E6" and z["M2"] == M) for M in (0., .01, .1, 1.)]; ax[2].bar(range(4), b11, width=.55, color=A); ax[2].set_xticks(range(4)); ax[2].set_xticklabels(["0", "0.01", "0.1", "1"]); ax[2].set_xlabel("price on the other $E_6$ forces"); ax[2].set_ylabel("energy of a flat wall"); ax[2].set_ylim(0, .125)
for i, v in enumerate(b11): ax[2].text(i, v + .003, "%.3f" % v if v > 1e-4 else "0", ha="center", fontsize=9)
f.tight_layout(); f.savefig(os.path.join(H, "fig_repel.pdf")); f.savefig(os.path.join(H, "fig_repel.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(9.8, 3.1)); J12 = lambda n: json.load(open(os.path.join(D8, "toe_pass13182_" + n + ".json")))
z12 = sorted({(r["adj"], r["forces"]) for r in J12("twist")["scan"] if r["dim"] == 5 and r["fund"] == 0 and r["sA"] == 1 and r["adj"] < 9}); ax[0].plot([0, 3, 3, 8.6], [78, 78, 24, 24], color="0.6", lw=1.3); ax[0].plot([p[0] for p in z12], [p[1] for p in z12], "o", color=A, ms=7); ax[0].set_ylim(0, 88); ax[0].set_xlabel("matter with the 78 labels, $a$"); ax[0].set_ylabel("force carriers left"); ax[0].text(.1, 70, "$E_6$ whole", fontsize=9, va="top"); ax[0].text(4.6, 28, "three $SU(3)$", fontsize=9)
u12 = np.linspace(2, 17.5, 200); L12 = lambda u: np.log(10) * u; A12 = np.array([59.01, 29.59, 8.44]); B12 = np.array([4.1, -19 / 6, -7]); E12 = 2 * np.array([2 / 15, 2, 4 / 3]) + 2 * np.array([4 / 15, 0, 2 / 3]); m12 = np.log(next(r["mass"] for r in J12("unify")["copies"] if r["copies"] == {"Q": 2, "D": 2}))
for i, (c12, nm) in enumerate(((A, "hypercharge"), ("0.35", "left"), ("0.65", "strong"))):
    y = A12[i] - B12[i] / 2 / np.pi * (L12(u12) - np.log(91.19)); ax[1].plot(u12, y, "--", color=c12, lw=1.1); ax[1].plot(u12, y - E12[i] / 2 / np.pi * np.maximum(0, L12(u12) - m12), color=c12, lw=2); ax[1].text(*((6.2, 56), (2.3, 36), (6.6, 15))[i], nm, fontsize=8.5)
ax[1].set_xlabel("energy (power of ten, GeV)"); ax[1].set_ylabel("inverse strength"); ax[1].set_ylim(5, 66)
for r in J12("barrier"):
    if r["turned"] == 0 and r["length"] == 16: n12 = np.arange(len(r["energy"])) * 25; ax[2].plot(n12[1:], r["energy"][1:], "-" if r["links"] == "E6" else "--", color=A if r["links"] == "E6" else "0.4", lw=1.8)
ax[2].text(890, .87, "three $SU(3)$", fontsize=8.5, ha="right", va="bottom"); ax[2].text(330, .45, "all of $E_6$", fontsize=8.5); ax[2].set_ylim(0, 1); ax[2].set_xlabel("steps"); ax[2].set_ylabel("energy of a flat slab")
f.tight_layout(); f.savefig(os.path.join(H, "fig_winding.pdf")); f.savefig(os.path.join(H, "fig_winding.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(9.8, 3.1)); J13 = lambda n: json.load(open(os.path.join(D8, "toe_pass13183_" + n + ".json")))
for j, nm in enumerate(("quarks", "leptons", "antiquarks")):
    for m in sorted({abs(n + j / 3) for n in range(-2, 3)}):
        if m < 1.8: ax[0].plot([j - .32, j + .32], [m, m], color=A if m == 0 else "0.5", lw=3.5 if m == 0 else 1.8)
ax[0].set_xticks(range(3)); ax[0].set_xticklabels(["quarks", "leptons", "antiquarks"]); ax[0].set_ylabel("mass (1/radius)"); ax[0].set_ylim(-.1, 1.8); ax[0].text(0, .07, "light", ha="center", fontsize=9)
q13 = J13("light")["mass"]; ax[1].axhspan(1e-3, 1e3, color="0.5", alpha=.2, lw=0); ax[1].plot([int(k) for k in q13], list(q13.values()), "o", color=A, ms=8); ax[1].set_yscale("log"); ax[1].set_ylim(1e-3, 1e15); ax[1].set_xlim(.5, 4.5); ax[1].set_xticks([1, 2, 3, 4]); ax[1].set_xlabel("full sets on the circle"); ax[1].set_ylabel("quark mass needed (GeV)"); ax[1].text(4.4, 3, "excluded", fontsize=9, ha="right")
k13 = np.arange(1, 61.); f13 = lambda z: (1 + z + z * z / 3) * np.exp(-z); u13 = [(78 + 0 * k13, 27 + 0 * k13), (np.where(k13 % 3 == 0, 78., -3.), np.where(k13 % 3 == 0, 27., 0.))]; L13 = np.linspace(3.9, 14, 500); v13 = np.array([min(((35 - 3 * a + 4 * b + 12 * a * f13(k13 * x)) / k13 ** 5).sum() for a, b in u13) / x ** 4 for x in L13]); s13 = next(r for r in J13("size") if (r["a"], r["b"]) == (12, 4))["turn_changes_at"][0]
ax[2].axvspan(3.9, s13, color=A, alpha=.15, lw=0); ax[2].plot(L13, 1000 * v13, color=A, lw=2); i13 = int(np.argmin(v13)); ax[2].plot(L13[i13], 1000 * v13[i13], "o", color=A, ms=7); ax[2].axhline(0, color="0.7", lw=.8); ax[2].set_xlim(3.9, 14); ax[2].set_ylim(1000 * v13[i13] * 1.4, -2500 * v13[i13]); ax[2].set_xlabel("size of the circle (1/mass)"); ax[2].set_ylabel("energy (arbitrary units)"); ax[2].text(8.5, -1500 * v13[i13], "$E_6$ whole", fontsize=9)
f.tight_layout(); f.savefig(os.path.join(H, "fig_points.pdf")); f.savefig(os.path.join(H, "fig_points.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(9.8, 3.1)); J14 = lambda n: json.load(open(os.path.join(D8, "toe_pass13184_" + n + ".json"))); e14 = J14("scalar")["two heights, left state"]["energy"]
for nm, c14, ls in (("leptons", "0.3", "--"), ("antiquarks", "0.6", "-."), ("quarks", A, "-")): y14 = [1e4 * v[nm] for v in e14.values()]; ax[0].plot([float(k) for k in e14], y14, ls, marker="o", color=c14, lw=2, ms=5, label=nm)
ax[0].set_xscale("log"); ax[0].set_xlabel("meeting cost with the heights"); ax[0].set_ylabel("energy ($10^{-4}$ units)"); ax[0].legend(frameon=False, fontsize=8.5, loc="lower left")
m14 = J14("space")["meets"]; b14 = [m14[k]["smallest_mismatch"] for k in ("leptons", "antiquarks", "quarks")]; ax[1].bar(range(3), b14, width=.55, color=["0.65", "0.65", A]); ax[1].set_xticks(range(3)); ax[1].set_xticklabels(["leptons", "antiquarks", "quarks"]); ax[1].set_xlabel("group that stays light"); ax[1].set_ylabel("smallest miss of the strengths"); ax[1].set_ylim(0, 9.5)
for i, v in enumerate(b14): ax[1].text(i, v + .2, "%.1f" % v if v > .1 else "< 0.1", ha="center", fontsize=9)
r14 = np.linspace(.75, 2, 300); ax[2].plot(r14, r14 ** -4. + 4 * r14 - 5, color=A, lw=2); ax[2].plot(1, 0, "o", color=A, ms=8); ax[2].axhline(0, color="0.7", lw=.8); ax[2].set_xlabel("size / stable size"); ax[2].set_ylabel("energy / $C$"); ax[2].set_ylim(-.3, 1.5)
f.tight_layout(); f.savefig(os.path.join(H, "fig_nine.pdf")); f.savefig(os.path.join(H, "fig_nine.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(9.8, 3.1)); J15 = lambda n: json.load(open(os.path.join(D8, "toe_pass13185_" + n + ".json"))); w15 = {float(k): v["energy"] for k, v in J15("win")["scan"].items() if v["energy"] and float(k) < 3}
for nm, c15, ls in (("leptons", "0.3", "--"), ("antiquarks", "0.6", "-."), ("quarks", A, "-")): ax[0].plot(list(w15), [1e4 * v[nm] for v in w15.values()], ls, marker="o", ms=4.5, color=c15, lw=2, label=nm)
ax[0].axvspan(0, .5, color="0.5", alpha=.2, lw=0); ax[0].text(.25, -.1, "unstable", rotation=90, ha="center", va="center", fontsize=9); ax[0].set_xlim(0, 2.1); ax[0].set_ylim(-1.3, 1.75); ax[0].set_xlabel("cubic cost / force"); ax[0].set_ylabel("energy ($10^{-4}$ units)"); ax[0].legend(frameon=False, fontsize=8.5, loc="upper right", ncol=2, columnspacing=.8, handlelength=1.6)
r15 = np.linspace(.9, 7, 400); v15 = r15 ** -6. - 5 * r15 ** -2. + 4 / r15; g15 = J15("grow"); t15 = g15["size_at_top"]; ax[1].plot(r15, v15, color=A, lw=2); ax[1].plot([1, t15], [0, t15 ** -6. - 5 * t15 ** -2. + 4 / t15], "o", color=A, ms=7); ax[1].text(1.15, -.07, "stable", fontsize=9); ax[1].text(t15, .9, "top", fontsize=9, ha="center"); ax[1].set_ylim(-.15, 1.05); ax[1].set_xlabel("size / stable size"); ax[1].set_ylabel("energy / $C$")
q15 = g15["runs"]; ax[2].plot([z["displacement"] for z in q15], [z["folds_of_growth"] for z in q15], "o-", color=A, lw=1.8, ms=6); ax[2].axhline(g15["folds_needed_for_magnetic_charges"], color="0.4", lw=1.2, ls="--"); ax[2].text(.5, 20.5, "needed", fontsize=9, va="bottom", ha="left"); ax[2].set_xscale("log"); ax[2].invert_xaxis(); ax[2].set_ylim(0, 23); ax[2].set_xlabel("distance from the top at the start"); ax[2].set_ylabel("growth (powers of $e$)")
f.tight_layout(); f.savefig(os.path.join(H, "fig_rule.pdf")); f.savefig(os.path.join(H, "fig_rule.png"), dpi=110)
f, ax = plt.subplots(1, 3, figsize=(9.8, 3.1)); J16 = lambda n: json.load(open(os.path.join(D8, "toe_pass13186_" + n + ".json"))); s16 = {z["sets"]: z for z in J16("solve")["sets"]}
c16 = np.array(s16[4]["curve"]); ax[0].plot(c16[:, 0], c16[:, 2], color=A, lw=2); ax[0].set_yscale("log"); ax[0].set_xlim(.5, 3); ax[0].set_ylim(1e10, 1e14); ax[0].axvline(.75, color="0.5", lw=1, ls=":"); ax[0].text(.82, 2e10, "3/4", fontsize=9); ax[0].set_xlabel("cubic cost / force"); ax[0].set_ylabel("heavy doublet mass (GeV)")
for n16, col, ls in ((2, "0.7", "-"), (3, "0.45", "-."), (4, A, "-"), (5, "0.2", "--")): z16 = np.array(s16[n16]["curve"]); ax[1].plot(z16[:, 0], z16[:, 1], ls, color=col, lw=2.2 if n16 == 4 else 1.6, label="%d sets" % n16)
ax[1].axhline(.5, color="0.5", lw=1, ls="--"); ax[1].set_xlim(.5, 4.6); ax[1].set_ylim(0, 9.5); ax[1].legend(frameon=False, fontsize=8.5, ncol=2, loc="upper right"); ax[1].set_xlabel("cubic cost / force"); ax[1].set_ylabel("miss of the strengths")
n16 = J16("circle")["neutrino_step"]
for i, k in enumerate(n16): q = n16[k]; ax[2].plot([i, i], [q[0], q[2]], color=A, lw=3); ax[2].plot(i, q[1], "o", color=A, ms=8)
ax[2].axhline(.0501, color="0.4", lw=1.2); ax[2].text(2.4, .047, "measured", fontsize=8.5, ha="right", va="top"); ax[2].set_yscale("log"); ax[2].set_xticks(range(3)); ax[2].set_xticklabels(["2/3", "1", "3/2"]); ax[2].set_xlim(-.5, 2.5); ax[2].set_xlabel("step price"); ax[2].set_ylabel("neutrino mass step (eV)")
f.tight_layout(); f.savefig(os.path.join(H, "fig_align.pdf")); f.savefig(os.path.join(H, "fig_align.png"), dpi=110)

f, ax = plt.subplots(1, 3, figsize=(9.8, 3.1)); J17 = lambda n: json.load(open(os.path.join(D8, "toe_pass13187_" + n + ".json"))); q = J17("ratio"); k = list(q["drift"])
ax[0].axhspan(*q["window"], color=A, alpha=.15, lw=0); ax[0].plot([float(x) for x in k], [q["drift"][x] for x in k], "o-", color=A, lw=2); ax[0].axhline(1, color="0.5", lw=1, ls=":"); ax[0].set_ylim(.9, 1.3); ax[0].text(-36, 1.155, "window for four sets", fontsize=8.5); ax[0].set_xlabel("running of the force (more matter to the right)"); ax[0].xaxis.label.set_size(8.5); ax[0].set_ylabel("cubic cost / force at the circle")
w17 = np.array([x for x in J17("decay")["windows"]["4"] if x[0] > 0]); ax[1].plot(w17[:, 0], w17[:, 2], color=A, lw=2, label="largest"); ax[1].plot(w17[:, 0], w17[:, 1], color=A, lw=2, ls="--", label="smallest"); ax[1].axvline(J17("decay")["yields"]["y_to_avoid"], color="0.5", lw=1, ls=":"); ax[1].set_xscale("log"); ax[1].set_ylim(.4, 1.45); ax[1].legend(frameon=False, fontsize=8.5, ncol=2, loc="upper left"); ax[1].set_xlabel("decay coupling y"); ax[1].set_ylabel("ratios that work")
t17 = J17("second"); x17 = [float(x) for x in t17["table"]]; ax[2].plot(x17, [v["largest_H"] for v in t17["table"].values()], color=A, lw=2); ax[2].plot(-t17["eta"], t17["H_circle"], "o", color="0.2", ms=8); ax[2].text(-t17["eta"] - .08, t17["H_circle"], "our circle", fontsize=8.5, ha="right", va="center"); ax[2].set_yscale("log"); ax[2].set_ylim(1e8, 2e15); ax[2].set_xlabel("sharpness of the top"); ax[2].set_ylabel("rate of growth (GeV)")
f.tight_layout(); f.savefig(os.path.join(H, "fig_parent.pdf")); f.savefig(os.path.join(H, "fig_parent.png"), dpi=110)

f, ax = plt.subplots(1, 3, figsize=(9.8, 3.1)); J18 = lambda n: json.load(open(os.path.join(D8, "toe_pass13188_" + n + ".json"))); p18 = [(4 * z["sets"] - 2, z["a"] - 3, z["right"]) for z in J18("need")] + [(z["q"], z["u"], z["right"]) for z in J18("rule")["new"]]
for r18, mk in ((True, "o"), (False, "x")): q = np.array([x[:2] for x in p18 if x[2] == r18]); ax[0].plot(q[:, 0], q[:, 1], mk, color=A if r18 else "0.35", ms=6, mew=1.8, label="works" if r18 else "fails")
ax[0].plot([2, 26], [2, 26], color="0.5", lw=1); ax[0].set_ylim(2, 33); ax[0].set_xlabel("net matter type"); ax[0].set_ylabel("net carrier type"); ax[0].legend(frameon=False, fontsize=8.5, loc="upper left", ncol=2)
m18 = J18("meet")
for i, z in enumerate(m18): [ax[1].plot(w, [i, i], color=A, lw=6, solid_capstyle="butt") for w in z["windows"]]
ax[1].text(.56, 5, "none", fontsize=8.5, va="center"); ax[1].axvline(1, color="0.4", lw=1.2, ls=":"); ax[1].set_yticks(range(len(m18))); ax[1].set_yticklabels(["%d, %d, %d" % (z["a"], z["sets"], z["spinless"]) for z in m18], fontsize=8.5); ax[1].set_ylim(5.6, -.6); ax[1].set_xlim(.48, 1.25); ax[1].set_xlabel("cubic cost / force"); ax[1].set_ylabel("a, N, n")
g18 = J18("low")["second_growth"]; x18 = [float(k) for k in g18]; ax[2].plot(x18, [v["powers_for_start_ripple"]["0.01"] for v in g18.values()], color=A, lw=2, label="available"); ax[2].plot(x18, [v["needed"] for v in g18.values()], color="0.35", lw=2, ls="--", label="needed"); ax[2].set_xscale("log"); ax[2].set_xlabel("rate of second growth (GeV)"); ax[2].set_ylabel("powers of e"); ax[2].legend(frameon=False, fontsize=8.5)
f.tight_layout(); f.savefig(os.path.join(H, "fig_limit.pdf")); f.savefig(os.path.join(H, "fig_limit.png"), dpi=110)

f, ax = plt.subplots(1, 3, figsize=(9.8, 3.1)); J19 = lambda n: json.load(open(os.path.join(D8, "toe_pass13189_" + n + ".json"))); g19 = np.array(J19("proof")["gaps"]); ax[0].axvspan(0, 1., color=A, alpha=.15, lw=0); ax[0].plot(g19[:, 0], np.minimum(g19[:, 1], 0), "o-", color=A, lw=2, ms=4); ax[0].axvline(1.0202, color="0.5", lw=1, ls=":"); ax[0].text(.45, -.1, "checked for\nall turns", fontsize=8.5, ha="center"); ax[0].set_xlabel("net matter / net carriers"); ax[0].set_ylabel("best rival minus our turn")
o19 = [z for z in J19("orbit") if z["cost"] == .0045]
for z in o19: b = z["best"][0]; ok = b["forces"] == 12 and b["light"] == [0, 0, 9]; ax[1].plot(z["x"], b["forces"], "o", color=A, mfc=A if ok else "white", ms=8, mew=1.8)
ax[1].set_yticks([8, 12]); ax[1].set_ylim(6.5, 13.5); ax[1].axvline(.4, color="0.5", lw=1, ls=":"); ax[1].text(.401, 7, "2/5", fontsize=8.5); ax[1].set_xlabel("family turn x"); ax[1].set_ylabel("our carriers left")
r19 = [z for z in J19("rescue")["scan"] + J19("stress")["high"] if z["x"] == .4 and z["miss"]]; r19.sort(key=lambda z: z["M"]); ax[2].plot([z["M"] for z in r19], [z["miss"] for z in r19], "o-", color=A, lw=2, label="one E8"); t19 = J19("stress")["towers"]; M19 = sorted({t[1] for t in t19}); ax[2].plot(M19, [min(t[3] for t in t19 if t[1] == m and t[2] == 20 and 1 <= t[0] <= 1.19) for m in M19], "s--", color="0.35", lw=1.8, label="five sets, ratio 1.0-1.19"); ax[2].axhline(.5, color="0.5", lw=1, ls="--"); ax[2].set_xscale("log"); ax[2].set_ylim(0, 6); ax[2].legend(frameon=False, fontsize=8.5, loc="upper right"); ax[2].set_xlabel("lightest turned carrier (GeV)"); ax[2].set_ylabel("miss of the strengths")
f.tight_layout(); f.savefig(os.path.join(H, "fig_rescue.pdf")); f.savefig(os.path.join(H, "fig_rescue.png"), dpi=110)

f, ax = plt.subplots(1, 2, figsize=(9.4, 3.5)); b20 = json.load(open(os.path.join(D8, "toe_pass13190_best.json")))
for m20, c20, s20, n20 in ((1e17, A, "o-", "turned carriers at 1e17 GeV"), (2e17, "0.3", "s--", "turned carriers at 2e17 GeV")):
    r20 = [z for z in b20 if z["M"] == m20]; x20 = [z["h"] for z in r20]; ax[0].plot(x20, [z["miss2"] for z in r20], s20, color=c20, lw=2, ms=6, label=n20); ax[1].plot(x20, [z["neutrino"][1] for z in r20], s20, color=c20, lw=2, ms=6, label=n20)
    if m20 == 1e17: ax[1].fill_between(x20, [z["neutrino"][0] for z in r20], [z["neutrino"][2] for z in r20], color=A, alpha=.15, lw=0)
ax[0].axhline(.5, color="0.5", lw=1, ls="--"); ax[1].axhline(.0501, color="0.5", lw=1, ls="--"); ax[1].text(3.1e16, .056, "measured", fontsize=9); ax[0].set_ylim(0, 3.2); ax[1].set_yscale("log"); ax[0].set_ylabel("smallest miss of the strengths"); ax[1].set_ylabel("larger neutrino mass step (eV)"); ax[0].legend(frameon=False, fontsize=9, loc="upper right")
for a20 in ax: a20.axvline(1.5e16, color="0.6", lw=1, ls=":"); a20.set_xlabel("height (GeV)")
f.tight_layout(); f.savefig(os.path.join(H, "fig_recount.pdf")); f.savefig(os.path.join(H, "fig_recount.png"), dpi=110)

f, ax = plt.subplots(1, 2, figsize=(9.4, 3.7)); r21 = [z for z in json.load(open(os.path.join(D8, "toe_pass13191_full.json")))["rows"] if z["m0"] == .3]; d21 = {}
for z in r21:
    if z["rule"] == "free": k21 = (z["M"], z["h"]); d21[k21] = min(d21.get(k21, (9, 0)), (z["miss"], z["neutrino"]))
g21 = [(k[0], k[1]) for k, v in d21.items() if v[0] < .5 and .025 < v[1] < .1]; e21 = [(k[0], k[1]) for k, v in d21.items() if v[0] < .5 and not .025 < v[1] < .1]
ax[0].plot(*zip(*e21), "o", mfc="white", color="0.45", ms=7, label="forces meet"); ax[0].plot(*zip(*g21), "o", color=A, ms=7, label="and the neutrinos fit"); ax[0].set_xscale("log"); ax[0].set_yscale("log"); ax[0].legend(frameon=False, fontsize=9); ax[0].set_xlabel("lightest turned carrier (GeV)"); ax[0].set_ylabel("height (GeV)")
for u21, l21, m21, c21 in zip(sorted({z["u"] for z in r21 if z["rule"] == "loop"}), ("k = 1/3", "k = 1", "k = 3"), "^so", ("0.6", "0.25", A)): q21 = [z for z in r21 if z["rule"] == "loop" and z["u"] == u21 and z["miss"] < .5]; ax[1].plot([z["h"] for z in q21], [z["neutrino"] for z in q21], m21, color=c21, ms=7, label=l21)
ax[1].axhline(.0501, color="0.5", lw=1, ls="--"); ax[1].text(4.2e16, .055, "measured", fontsize=9); ax[1].set_xscale("log"); ax[1].set_yscale("log"); ax[1].set_ylim(1e-3, .15); ax[1].legend(frameon=False, fontsize=9, loc="lower left"); ax[1].set_xlabel("height (GeV)"); ax[1].set_ylabel("typical neutrino mass step (eV)")
from matplotlib.ticker import NullFormatter
ax[1].xaxis.set_minor_formatter(NullFormatter()); ax[1].set_xticks([1e16, 2e16, 4e16, 8e16]); ax[1].set_xticklabels(["1e16", "2e16", "4e16", "8e16"]); ax[0].set_xlim(1.7e16, 7e17)
f.tight_layout(); f.savefig(os.path.join(H, "fig_fullcount.pdf")); f.savefig(os.path.join(H, "fig_fullcount.png"), dpi=110)

f, ax = plt.subplots(1, 2, figsize=(9.4, 3.6)); o22 = [z for z in json.load(open(os.path.join(D8, "toe_pass13192_own.json"))) if z["x"] == .4]; r22 = [r for z in o22 for r in z["rows"]]; g22 = [r for r in r22 if .025 < r["neutrino"] < .1]; e22 = [r for r in r22 if not .025 < r["neutrino"] < .1]
ax[0].plot([r["h"] for r in e22], [r["miss"] for r in e22], "o", mfc="white", color="0.55", ms=4.5, label="other worlds"); ax[0].plot([r["h"] for r in g22], [r["miss"] for r in g22], "o", color=A, ms=5.5, label="neutrinos fit"); ax[0].axhline(.5, color="0.4", lw=1, ls="--"); ax[0].set_xscale("log"); ax[0].set_ylim(0, 4); ax[0].set_xlim(3e15, 1e17); ax[0].legend(frameon=False, fontsize=9, loc="upper right"); ax[0].set_xlabel("height (GeV)"); ax[0].set_ylabel("miss of the strengths")
for z in sorted([z for z in o22 if z["f"] == .1], key=lambda z: z["d"]): ok = z["forces"] == 12 and z["light"] == [0, 0, 9]; ax[1].plot(z["d"], z["turn"], "o", color=A, mfc=A if ok else "white", ms=8, mew=1.8)
ax[1].axvline(.075, color="0.5", lw=1, ls=":"); ax[1].set_xlabel("mass of the partners x radius"); ax[1].set_ylabel("carriers left by the turn (of 78)"); ax[1].text(.01, 27, "right world", fontsize=9); ax[1].text(.095, 62, "wrong worlds", fontsize=9, ha="center"); ax[1].set_ylim(0, 84)
f.tight_layout(); f.savefig(os.path.join(H, "fig_partner.pdf")); f.savefig(os.path.join(H, "fig_partner.png"), dpi=110)

f, ax = plt.subplots(1, 2, figsize=(9.6, 3.6)); d23 = json.load(open(os.path.join(D8, "toe_pass13193_door.json"))); p23 = json.load(open(os.path.join(D8, "toe_pass13192_partner.json")))["count"]; w23 = json.load(open(os.path.join(D8, "toe_pass13192_own.json")))
v23 = [("loop, as estimated", min(r["miss"] for r in d23["loop"] if r["scale"] == 1)), ("loop, ten times more", min(r["miss"] for r in d23["loop"] if r["scale"] == 10)), ("twist around the circle", min(r["miss"] for r in p23)), ("flux", min(r["miss"] for r in d23["flux"])), ("put in by hand", min(r["miss"] for z in w23 if z["x"] == .4 for r in z["rows"] if .025 < r["neutrino"] < .1))]
ax[0].barh(range(5), [v for _, v in v23], height=.55, color=["0.6"] * 4 + [A]); ax[0].set_yticks(range(5)); ax[0].set_yticklabels([n for n, _ in v23]); ax[0].invert_yaxis(); ax[0].axvline(.5, color="0.3", lw=1, ls="--"); ax[0].set_xlabel("best miss of the strengths"); ax[0].set_xlim(0, 6.6)
for i, (_, v) in enumerate(v23): ax[0].text(v + .12, i, "%.1f" % v, va="center", fontsize=9)
import sys; sys.path.insert(0, os.path.join(D8, "..", "analysis")); import toe_pass13193_third as T23
R23 = T23.scan()["True"]; e23 = np.logspace(3, 17, 29); y23 = [min((r[0] for r in R23 if a <= r[3] < b), default=np.nan) for a, b in zip(e23[:-1], e23[1:])]; m23 = np.sqrt(e23[:-1] * e23[1:]); ax[1].plot(m23, y23, "o-", color=A, lw=2, ms=4); ax[1].axhline(.5, color="0.3", lw=1, ls="--"); ax[1].axvspan(1e3, 1e13, color="0.88", lw=0); ax[1].text(1e8, .25, "protons decay too fast", fontsize=9, ha="center"); ax[1].set_xscale("log"); ax[1].set_xlim(1e3, 1e17); ax[1].set_ylim(0, None); ax[1].set_xlabel("mass of the coloured twin (GeV)"); ax[1].set_ylabel("best miss of the strengths")
f.tight_layout(); f.savefig(os.path.join(H, "fig_orbits.pdf")); f.savefig(os.path.join(H, "fig_orbits.png"), dpi=110)

import sys; sys.path.insert(0, os.path.join(D8, "..", "analysis")); import toe_pass13194_meet as M24
f, ax = plt.subplots(1, 2, figsize=(9.6, 3.6)); x24 = np.arange(5)
for k, (n, v, cl) in enumerate((("generic numbers", [0, 0, 1, 1, 0], "0.75"), ("failure on a ring of five", [1, 1, 2, 2, 1], "0.45"), ("failure at a fixed point", [1, 0, 2, 2, 0], A))): ax[0].bar(x24 + .27 * (k - 1), v, width=.25, color=cl, label=n)
ax[0].set_xticks(x24); ax[0].set_xticklabels(["0\nlost", "1\ntwin", "2\nHiggs", "3\nHiggs", "4\ntwin"]); ax[0].set_yticks([0, 1, 2]); ax[0].set_ylim(0, 3.1); ax[0].set_xlabel("clock charge"); ax[0].set_ylabel("number of modes"); ax[0].legend(frameon=False, fontsize=8.5, loc="upper left")
h24 = np.logspace(3, 16, 27); y24 = [min(np.ptp(M24.miss(m, s, max(h, s), q * m)) for m in np.logspace(15, 17, 21) for s in np.logspace(3, 5, 7) for q in (.01, .03, .1, .3, 1.)) for h in h24]; ax[1].plot(h24, y24, "o-", color=A, lw=2, ms=4); ax[1].axhline(.5, color="0.3", lw=1, ls="--"); ax[1].set_xscale("log"); ax[1].set_ylim(0, None); ax[1].set_xlabel("mass of the second Higgs pair (GeV)"); ax[1].set_ylabel("best miss (partners below $10^5$ GeV)")
f.tight_layout(); f.savefig(os.path.join(H, "fig_fatpoint.pdf")); f.savefig(os.path.join(H, "fig_fatpoint.png"), dpi=110)

import sys; sys.path.insert(0, os.path.join(D8, "..", "analysis")); import toe_pass13195_run as R25
f, ax = plt.subplots(1, 2, figsize=(9.6, 3.6)); y25 = np.arange(3); q25, h25 = [1, 0, 0], [1, 1, 2]
ax[0].barh(y25 - .17, q25, height=.3, color="0.45", label="extra quark pairs"); ax[0].barh(y25 + .17, h25, height=.3, color=A, label="extra Higgs pairs"); ax[0].set_yticks(y25); ax[0].set_yticklabels(["last section\n(given up)", "new, generic\n(no top mass)", "new, one zero\n(top is heavy)"]); ax[0].invert_yaxis(); ax[0].set_xticks([0, 1, 2]); ax[0].set_xlim(0, 3.2); ax[0].set_xlabel("number of extra massless pairs"); ax[0].legend(frameon=False, fontsize=8.5, loc="upper right")
b25 = json.load(open(os.path.join(D8, "toe_pass13195_run.json"))); g25 = b25["g"]; k25 = np.linspace(.2, 2, 25)
for tb, cl in ((2, "0.55"), (10, A)): ax[1].plot(k25, [R25.top(k * g25, *b25["best"][1:4], tb) for k in k25], color=cl, lw=2, label="ratio of Higgs fields %d" % tb)
ax[1].axhline(163, color="0.3", lw=1, ls="--"); ax[1].text(1.35, 155, "measured", fontsize=9, va="top"); ax[1].set_xlabel("coupling / strength at the meeting point"); ax[1].set_ylabel("running top mass (GeV)"); ax[1].set_ylim(0, 210); ax[1].legend(frameon=False, fontsize=8.5, loc="lower right")
f.tight_layout(); f.savefig(os.path.join(H, "fig_fullheight.pdf")); f.savefig(os.path.join(H, "fig_fullheight.png"), dpi=110)

import sys; sys.path.insert(0, os.path.join(D8, "..", "analysis")); import toe_pass13196_susy as S26
f, ax = plt.subplots(1, 2, figsize=(9.6, 3.4)); ax[0].barh([1], [4], height=.45, color=A, label="our field"); ax[0].barh([1], [5.95], left=[4.05], height=.45, color="0.6", label="second field"); ax[0].barh([0], [10], height=.45, color="0.3", label="needed"); ax[0].set_yticks([0, 1]); ax[0].set_yticklabels(["needed", "supplied"]); ax[0].set_ylim(-.5, 2.1); ax[0].set_xlabel("units of curvature"); ax[0].legend(frameon=False, fontsize=8.5, ncol=3, loc="upper center")
d26 = np.linspace(20, 35, 40)
for b, cl, n in ((27, A, "no light hidden matter"), (20, "0.55", "some light hidden matter")): ax[1].plot(d26, [S26.m(2e16, x, 0, b) for x in d26], color=cl, lw=2, label=n)
ax[1].axhspan(1e3, 1e5, color="0.88", lw=0); ax[1].axvline(25, color="0.3", lw=1, ls="--"); ax[1].text(25.3, 3e-3, "as strong as ours", fontsize=9); ax[1].set_yscale("log"); ax[1].set_ylim(1e-3, 1e8); ax[1].set_xlabel("weakness of the hidden force (inverse strength)"); ax[1].set_ylabel("gravitino mass (GeV)"); ax[1].legend(frameon=False, fontsize=8.5, loc="upper right")
f.tight_layout(); f.savefig(os.path.join(H, "fig_onehiggs.pdf")); f.savefig(os.path.join(H, "fig_onehiggs.png"), dpi=110)

d27 = json.load(open(os.path.join(D8, "toe_pass13197_forces.json"))); f, ax = plt.subplots(1, 2, figsize=(9.6, 3.4))
for tw, cl, n in ((False, "0.55", "first order"), (True, A, "with second order")): r27 = [r for r in d27 if r["two"] == tw and r["mX"] is None]; ax[0].plot([r["ms"] for r in r27], [r["best_miss"] for r in r27], "o-", color=cl, lw=2, label=n)
ax[0].axhline(.5, color="0.3", lw=1, ls="--"); ax[0].set_xscale("log"); ax[0].set_ylim(0, 1.15); ax[0].set_xlabel("mass of the partners (GeV)"); ax[0].set_ylabel("miss of the three forces"); ax[0].legend(frameon=False, fontsize=8.5, loc="upper left")
t27 = np.linspace(0, 6, 100); ax[1].plot(t27, np.exp(-2 * np.pi * t27), color=A, lw=2); ax[1].axhspan(.005, .5, color="0.85", lw=0); ax[1].axhspan(1e-17, 1.1e-11, color="0.93", lw=0); ax[1].text(5.9, .05, "needed for the bottom quark", ha="right", va="center", fontsize=9); ax[1].text(.15, 1e-14, "proton safe", va="center", fontsize=9); ax[1].set_yscale("log"); ax[1].set_ylim(1e-17, 2); ax[1].set_xlim(0, 6); ax[1].set_xlabel("size of the line (string units)"); ax[1].set_ylabel("strength of a wrapped string")
f.tight_layout(); f.savefig(os.path.join(H, "fig_noleft.pdf")); f.savefig(os.path.join(H, "fig_noleft.png"), dpi=110)

d28 = json.load(open(os.path.join(D8, "toe_pass13198_sizes.json")))["seeds"]; f, ax = plt.subplots(1, 2, figsize=(9.6, 3.4)); ax[0].axhspan(.74, 1.1, color="0.88", lw=0)
for i, (k, n) in enumerate((("up", "top"), ("down", "bottom"), ("lepton", "tau"))): v28 = np.array([r[k][0] for r in d28]); ax[0].scatter(i + np.linspace(-.18, .18, len(v28)), v28, s=26, color=A, edgecolor="white", lw=.5, zorder=3); ax[0].plot([i - .28, i + .28], [np.median(v28)] * 2, color="0.2", lw=2, zorder=4)
ax[0].set_xticks(range(3)); ax[0].set_xticklabels(["top", "bottom", "tau"]); ax[0].set_ylim(0, 4); ax[0].set_ylabel("coupling / force strength"); ax[0].text(1.5, 3.6, "line: middle value", fontsize=9)
import toe_pass13198_light as L28
m28 = np.logspace(3, 8.5, 80)
for tb, cl, n in ((5, A, "ratio of Higgs fields 5"), (50, "0.5", "ratio of Higgs fields 50")): ax[1].plot(m28, [L28.kappa(x, 1e3, tb) for x in m28], color=cl, lw=2, label=n)
ax[1].axhline(1, color="0.3", lw=1, ls="--"); ax[1].set_xscale("log"); ax[1].set_yscale("log"); ax[1].set_ylim(1e-12, 1e3); ax[1].set_xlabel("mass of the scalar partners (GeV)"); ax[1].set_ylabel("largest allowed proton coupling"); ax[1].legend(frameon=False, fontsize=8.5, loc="lower right")
f.tight_layout(); f.savefig(os.path.join(H, "fig_sizes.pdf")); f.savefig(os.path.join(H, "fig_sizes.png"), dpi=110)

d29 = json.load(open(os.path.join(D8, "toe_pass13199_sizes.json")))["runs"]; f, ax = plt.subplots(1, 2, figsize=(9.6, 3.6), gridspec_kw=dict(width_ratios=[1, 1.45])); ax[0].axhspan(.74, 1.1, color="0.9", lw=0)
for r in d29: ax[0].plot([0, 1], [r["level_0"]["up"], r["level_2"]["up"]], color="0.65", lw=1, zorder=2); ax[0].scatter([0, 1], [r["level_0"]["up"], r["level_2"]["up"]], s=30, color=["0.5", A], edgecolor="white", lw=.5, zorder=3)
ax[0].set_xticks([0, 1]); ax[0].set_xticklabels(["trial shapes", "fitted shapes"]); ax[0].set_xlim(-.3, 1.3); ax[0].set_ylim(0, None); ax[0].set_ylabel("top coupling / force strength")
import toe_pass13199_loops as L29
n29 = ["charm", "up", "strange", "down", "muon", "electron", "$V_{us}$", "$V_{cb}$", "$V_{ub}$", "$V_{td}$"]
for off, cl, sp, lb in ((-.14, "0.5", .5, "partners of similar mass"), (.14, A, 2.5, "partners of very different mass")):
    z29 = L29.sample(np.random.default_rng(0), 20000, .8, sp) / np.array(list(L29.DATA.values())); p29 = np.percentile(z29, [10, 50, 90], axis=0); ax[1].vlines(np.arange(10) + off, p29[0], p29[2], color=cl, lw=2); ax[1].scatter(np.arange(10) + off, p29[1], s=28, color=cl, edgecolor="white", lw=.5, zorder=3, label=lb)
ax[1].axhline(1, color="0.3", lw=1, ls="--"); ax[1].set_yscale("log"); ax[1].set_ylim(1e-8, 1e3); ax[1].set_xticks(range(10)); ax[1].set_xticklabels(n29, rotation=40, ha="right"); ax[1].set_ylabel("loop result / measured"); ax[1].legend(frameon=False, fontsize=8.5, loc="upper left", ncol=2)
f.tight_layout(); f.savefig(os.path.join(H, "fig_quiet.pdf")); f.savefig(os.path.join(H, "fig_quiet.png"), dpi=110)

d30 = json.load(open(os.path.join(D8, "toe_pass13200_sizes.json"))); a30 = json.load(open(os.path.join(D8, "toe_pass13200_arrow.json"))); f, ax = plt.subplots(1, 2, figsize=(9.6, 3.7), gridspec_kw=dict(width_ratios=[1.45, 1])); n30 = ["strange/\nbottom", "muon/\ntau", "$V_{ts}$", "down/\nbottom", "electron/\ntau", "$V_{td}$"]; k30 = ["s_b", "mu_tau", "Vts", "d_b", "e_tau", "Vtd"]
for off, cl, nm, lb in ((-.14, "0.5", "one", "one small number"), (.14, A, "two", "two small numbers")):
    p30 = np.array([d30[nm]["summary"]["spread"][k] for k in k30]); ax[0].vlines(np.arange(6) + off, p30[:, 0], p30[:, 2], color=cl, lw=2); ax[0].scatter(np.arange(6) + off, p30[:, 1], s=32, color=cl, edgecolor="white", lw=.5, zorder=3, label=lb)
ax[0].axhline(1, color="0.3", lw=1, ls="--"); ax[0].axvline(2.5, color="0.85", lw=1); ax[0].set_yscale("log"); ax[0].set_ylim(.08, 700); ax[0].text(1, 130, "used to choose the number", ha="center", fontsize=8.5, color="0.35"); ax[0].text(4, 130, "first family", ha="center", fontsize=8.5, color="0.35"); ax[0].set_xticks(range(6)); ax[0].set_xticklabels(n30, fontsize=8.5); ax[0].set_ylabel("computed / measured"); ax[0].legend(frameon=False, fontsize=8.5, loc="upper left", ncol=2)
ax[1].plot([r["M"] for r in a30], [r["best_return"] for r in a30], "o-", color=A, lw=2, ms=6, mec="white", mew=.5); ax[1].set_ylim(0, 1.02); ax[1].set_xticks(range(0, 11, 2)); ax[1].set_xlabel("blank bits in the ring"); ax[1].set_ylabel("best chance to be back at the start")
for z in ax: z.spines[["top", "right"]].set_visible(False)
f.tight_layout(); f.savefig(os.path.join(H, "fig_lightsrc.pdf")); f.savefig(os.path.join(H, "fig_lightsrc.png"), dpi=110)

r31 = json.load(open(os.path.join(D8, "toe_pass13201_ranks.json")))["S"]; g31 = {}
for k, v in r31.items(): t = json.loads(k); g31[t[0], t[1]] = g31.get((t[0], t[1]), 0) + v[0]
a31 = json.load(open(os.path.join(D8, "toe_pass13200_arrow.json"))); f, ax = plt.subplots(1, 2, figsize=(9.6, 3.8), gridspec_kw=dict(width_ratios=[1.1, 1])); ax[0].axhspan(-.5, 1.5, xmin=.5, color="0.92", lw=0); ax[0].scatter([k[0] for k in g31], [k[1] for k in g31], s=[v * .24 for v in g31.values()], color=A, edgecolor="white", lw=.5, zorder=3)
for (x, y), v in g31.items(): ax[0].text(x, y + (.05 if v > 1500 else .17), str(v), ha="center", va="center" if v > 1500 else "bottom", fontsize=8.5, color="white" if v > 1500 else "0.25", zorder=4)
ax[0].text(3, .1, "needed:\nnarrow window", ha="center", fontsize=8.5, color="0.35"); ax[0].set_xlim(-.5, 3.5); ax[0].set_ylim(-.5, 3.5); ax[0].set_xticks(range(4)); ax[0].set_yticks(range(4)); ax[0].set_xlabel("heavy up-type quarks"); ax[0].set_ylabel("neutrino couplings")
for par, cl, lb in ((0, A, "even ring"), (1, "0.5", "odd ring")): z31 = [r for r in a31 if r["M"] and r["M"] % 2 == par]; ax[1].plot([r["M"] for r in z31], [r["best_return"] for r in z31], "o-", color=cl, lw=2, ms=7, mec="white", mew=.5, label=lb)
ax[1].set_yscale("log"); ax[1].set_xticks(range(1, 11)); ax[1].set_xlabel("blank bits in the ring"); ax[1].set_ylabel("best chance to be back at the start"); ax[1].legend(frameon=False, fontsize=9)
for z in ax: z.spines[["top", "right"]].set_visible(False)
f.tight_layout(); f.savefig(os.path.join(H, "fig_charmnu.pdf")); f.savefig(os.path.join(H, "fig_charmnu.png"), dpi=110)

h32 = json.load(open(os.path.join(D8, "toe_pass13202_histories.json"))); f, ax = plt.subplots(1, 2, figsize=(9.6, 3.8), gridspec_kw=dict(width_ratios=[1.25, 1]))
b32 = [("forces meet", 1e3, 9e4, "0.55"), ("Higgs mass,\nratio 50", 1.1e4, 1.8e4, A), ("Higgs mass,\nratio 1 to 1.5", 1e8, 3e12, A), ("proton, with\ncharm from loops", 1e9, 5e10, A)]
for i, (nm, lo, hi, cl) in enumerate(b32[::-1]): ax[0].barh(i, np.log10(hi) - np.log10(lo), left=np.log10(lo), height=.42, color=cl, lw=0)
ax[0].set_yticks(range(4)); ax[0].set_yticklabels([b[0] for b in b32[::-1]], fontsize=9); ax[0].set_xticks(range(3, 14, 2)); ax[0].set_xticklabels(["$10^{%d}$" % k for k in range(3, 14, 2)]); ax[0].set_xlim(2.7, 13); ax[0].set_xlabel("partner mass in GeV")
for k, cl, lb in (("ring_best_after_20", "0.5", "fixed order"), ("mean_best_after_20", A, "every cell equally likely")): ax[1].plot([r["M"] for r in h32], [r[k] for r in h32], "o-", color=cl, lw=2, ms=7, mec="white", mew=.5, label=lb)
ax[1].set_yscale("log"); ax[1].set_xticks(range(1, 9)); ax[1].set_xlabel("blank bits"); ax[1].set_ylabel("best chance to be back at the start"); ax[1].legend(frameon=False, fontsize=9, loc="lower left")
for z in ax: z.spines[["top", "right"]].set_visible(False)
f.tight_layout(); f.savefig(os.path.join(H, "fig_allroads.pdf")); f.savefig(os.path.join(H, "fig_allroads.png"), dpi=110)
# pass 13203: the new model and the price of an arrow
d33 = json.load(open(D8 + "/toe_pass13203_down.json")); law = json.load(open(D8 + "/toe_pass13203_law.json"))
fig, (a33, b33) = plt.subplots(1, 2, figsize=(10, 3.9)); cols = [A, "#9ec3f0", "#c9c9c4", "#8a8a85"]
lab = ["both numbers kept", "only lepton number kept", "only baryon number kept", "neither kept"]; n = np.zeros((4, 3))
for x in d33["rows"]:
    lep = x["QdL_span"] == 1 and x["eWW"] == 0; n[(0 if not x["udd"] else 1) if lep else (2 if not x["udd"] else 3), x["up"] - 1] += 1
left = np.zeros(3)
for k in range(4):
    a33.barh(range(3), n[k], left=left, color=cols[k], edgecolor="white", linewidth=1.5, height=.6, label=lab[k])
    for i in range(3):
        if n[k, i] > 25: a33.text(left[i] + n[k, i] / 2, i, "%d" % n[k, i], ha="center", va="center", fontsize=8, color="white" if k in (0, 3) else "#222222")
    left += n[k]
a33.set_yticks(range(3)); a33.set_yticklabels(["top only", "top, charm", "all three"]); a33.set_ylabel("heavy up-type quarks"); a33.set_xlabel("number of computed models"); a33.legend(fontsize=7.5, frameon=False, loc="upper center", bbox_to_anchor=(.5, 1.2), ncol=2)
M = [r["M"] for r in law["rows"]]; b33.semilogy(M, [r["total"] for r in law["rows"]], color=A, lw=2, label="formula"); s = [r for r in law["rows"] if "measured_at_best_tick" in r]; b33.errorbar([r["M"] for r in s], [r["measured_at_best_tick"] for r in s], [r["spread"] for r in s], fmt="o", color="#222222", ms=5, label="simulated worlds"); b33.axvline(law["crossover_bits"], color="#8a8a85", lw=1, ls=":"); b33.text(law["crossover_bits"] + .15, .1, "from here each bit\nonly halves it", fontsize=8, color="#555555")
b33.set_xlabel("blank bits"); b33.set_ylabel("chance to be back at the start"); b33.legend(fontsize=8, frameon=False, loc="lower left")
for x in (a33, b33): x.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(os.path.join(H, "fig_newmodel.pdf")); fig.savefig(os.path.join(H, "fig_newmodel.png"), dpi=110)
# pass 13204: one knob for the masses and its price
f34 = json.load(open(D8 + "/toe_pass13204_fit.json")); l34 = json.load(open(D8 + "/toe_pass13204_light.json")); p34 = json.load(open(D8 + "/toe_pass13204_price.json"))
fig, (a34, b34) = plt.subplots(1, 2, figsize=(10, 4.1)); t34 = [r for r in f34["table"] if r["knob"] == "A" and r["flat"] == 0 and r["k"] >= 1]
for key, name, col in (("ct", "charm / top", "#1f77e0"), ("Vus", "mixing 1-2", "#1baf7a"), ("Vcb", "mixing 2-3", "#eda100"), ("etau", "electron / tau", "#4a3aa7")):
    a34.loglog([r["k"] for r in t34], [r["median"][key] for r in t34], "-o", ms=5, lw=2, color=col, label=name); a34.plot([130, 190], [f34["measured"][key]] * 2, color=col, lw=4, solid_capstyle="butt")
a34.text(157, .5, "measured", ha="center", fontsize=8, color="#444444"); a34.set_xlabel("knob"); a34.set_ylabel("typical ratio"); a34.legend(fontsize=8, frameon=False, loc="lower left")
v34 = [r for r in l34 if r["knob"] == "all"]; b34.loglog([r["k"] for r in v34], [r["low"][1] / v34[0]["low"][1] for r in v34], "-o", lw=2, ms=5, color="#1f77e0", label="all optional terms (orders all masses)")
w34 = [x for x in p34 if x["power"] == [0, 0, 1, 0, 0, 1, 0]][0]["rows"]; b34.loglog([r["k"] for r in w34], [r["low"][1] / w34[0]["low"][1] for r in w34], "-s", lw=2, ms=5, color="#eda100", label="two terms with z3 (orders charm only)")
b34.set_ylim(1e-5, 100); b34.set_xlabel("knob"); b34.set_ylabel("lightest coloured partner, relative"); b34.legend(fontsize=8, frameon=False, loc="upper left")
for x in (a34, b34): x.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(os.path.join(H, "fig_oneknob.pdf")); fig.savefig(os.path.join(H, "fig_oneknob.png"), dpi=110)
# pass 13205: two knobs
d35 = json.load(open(D8 + "/toe_pass13205_two.json")); e35 = json.load(open(D8 + "/toe_pass13205_limit.json")); m35 = dict(ct=.003, sb=.018, mutau=.059, etau=2.8e-4, btau=.8, Vcb=.04, Vub=.0035, Vus=.225)
n35 = ["charm / top", "strange / bottom", "muon / tau", "electron / tau", "bottom / tau", "mixing 2-3", "mixing 1-3", "mixing 1-2"]
fig, (a35, b35) = plt.subplots(1, 2, figsize=(10, 4.3), gridspec_kw=dict(width_ratios=[1.35, 1]))
c35 = {(x["p"], x["q"]): x["median"] for x in d35["cells"]}; ev35 = d35["best"]; y35 = np.arange(8)[::-1]
for lab, v, mk, col in (("knobs at 1", c35[1, 1], "o", "#a8a8a2"), ("two knobs, typical", c35[30, 100], "s", "#1f77e0"), ("best single member", ev35, "D", "#eda100")):
    a35.semilogx([v[k] / m35[k] for k in m35], y35, mk, color=col, ms=7, label=lab, markeredgecolor="white")
a35.axvline(1, color="#444444", lw=1); a35.set_yticks(y35); a35.set_yticklabels(n35); a35.set_xlabel("computed / measured"); a35.legend(fontsize=8, frameon=False, loc="upper center", bbox_to_anchor=(.5, 1.14), ncol=3)
t35 = [x for x in e35 if x["p"] == 1]
for k, lab, col in (("ct", "charm / top", "#1f77e0"), ("colour", "lightest coloured partner", "#eda100"), ("field", "health of the field", "#1baf7a"), ("smooth", "health of the space", "#4a3aa7")):
    b35.loglog([x["q"] for x in t35], [x["median"][k] / t35[0]["median"][k] for x in t35], "-o", lw=2, ms=5, color=col, label=lab)
b35.set_ylim(1e-7, 1e3); b35.set_xlabel("second knob q"); b35.set_ylabel("compared with q = 1"); b35.legend(fontsize=8, frameon=False, loc="lower left")
for x in (a35, b35): x.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(os.path.join(H, "fig_twoknobs.pdf")); fig.savefig(os.path.join(H, "fig_twoknobs.png"), dpi=110)

# pass 13206: the ninth number and the tiny source
v36 = json.load(open(D8 + "/toe_pass13206_vtd.json"))["rows"]; s36 = [x for x in json.load(open(D8 + "/toe_pass13206_source.json")) if x.get("rank") == 3 and x["ed"] > 0]
fig, (a36, b36) = plt.subplots(1, 2, figsize=(10, 4.2)); q36 = [x for x in v36 if x["p"] == 1]
for k, m, lab, col in (("ct", .003, "charm / top", "#1f77e0"), ("Vtd", .0086, "mixing top to down", "#eda100"), ("J", 3e-5, "matter antimatter number J", "#1baf7a")):
    a36.loglog([x["q"] for x in q36], [x[k] / m for x in q36], "-o", lw=2, ms=6, color=col, label=lab)
for k, lab, col, mk in (("db", "down / bottom", "#4a3aa7", "s"), ("Vtd", "mixing top to down", "#eda100", "o"), ("J", "matter antimatter number J", "#1baf7a", "o")):
    b36.loglog([x["ed"] for x in s36], [x["median"][k] for x in s36], "-" + mk, lw=2, ms=6, color=col, label=lab)
b36.axvline(np.exp(-2 * np.pi), color="#888888", lw=1, ls="--"); b36.text(np.exp(-2 * np.pi) * 1.1, .024, "exp(-2 pi)", fontsize=8, color="#444444")
for x, t in ((a36, "second knob q"), (b36, "size of the tiny source (bottom = 1)")):
    x.axhline(1, color="#444444", lw=1); x.set_xlabel(t); x.set_ylabel("computed / measured"); x.legend(fontsize=8, frameon=False, loc="lower left" if x is a36 else "upper left"); x.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(os.path.join(H, "fig_ninth.pdf")); fig.savefig(os.path.join(H, "fig_ninth.png"), dpi=110)

# pass 13207: points or a line; twelve numbers
w37 = json.load(open(D8 + "/toe_pass13207_whole.json")); c37 = json.load(open(D8 + "/toe_pass13207_control.json")); m37 = {x["support"]: max(x["lifted"]) for x in c37["safe"] + c37["others"]}; f37 = json.load(open(D8 + "/toe_pass13207_fit.json"))[0]
fig, (a37, b37) = plt.subplots(1, 2, figsize=(10, 4.4), gridspec_kw=dict(width_ratios=[1, 1.15])); j37 = np.random.default_rng(0)
for t, g, lab, col, mk in (("points", "safe", "proton safe (24)", "#1f77e0", "o"), ("points", "others", "other, torn at points (32)", "#a8a8a2", "o"), ("line", "others", "other, torn along a line (5)", "#eda100", "D")):
    q37 = [x for x in w37 if x["tear"] == t and x["group"] == g]; a37.semilogy([x["missing"][2] + .25 * (j37.random() - .5) for x in q37], [max(m37[x["support"]], 1e-15) for x in q37], mk, ms=8, color=col, markeredgecolor="white", label=lab)
a37.set_xlabel("size of the tear (missing polynomials of degree 7)"); a37.set_ylabel("largest coupling of three lifted waves"); a37.legend(fontsize=8, frameon=False, loc="center left")
n37 = dict(ut="up / top", ct="charm / top", db="down / bottom", sb="strange / bottom", etau="electron / tau", mutau="muon / tau", btau="bottom / tau", Vus="mixing 1-2", Vcb="mixing 2-3", Vub="mixing up-bottom", Vtd="mixing top-down", J="matter antimatter J"); g37 = dict(ut=7e-6, ct=.003, db=9e-4, sb=.018, etau=2.8e-4, mutau=.059, btau=.8, Vus=.225, Vcb=.04, Vub=.0035, Vtd=.0086, J=3e-5); y37 = np.arange(12)[::-1]
b37.axvspan(.5, 2, color="#eeeeea", lw=0); b37.axvline(1, color="#444444", lw=1); b37.semilogx([abs(f37["numbers"][k]) / g37[k] for k in n37], y37, "D", ms=7, color="#1f77e0", markeredgecolor="white"); b37.set_xlim(.2, 5); b37.set_xticks([.25, .5, 1, 2, 4]); b37.set_xticklabels(["1/4", "1/2", "1", "2", "4"]); b37.minorticks_off(); b37.set_yticks(y37); b37.set_yticklabels(list(n37.values())); b37.set_xlabel("computed / measured")
for x in (a37, b37): x.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(os.path.join(H, "fig_torn.pdf")); fig.savefig(os.path.join(H, "fig_torn.png"), dpi=110)
Lq = json.load(open(D8 + "/toe_pass13208_loops.json")); Hy = json.load(open(D8 + "/toe_pass13208_hym_1.json")); figu, axu = plt.subplots(1, 2, figsize=(10, 4.1)); B2u = "#d9601a"
lbu = [("down / bottom", "db"), ("up / top", "ut"), ("top to down mixing", "Vtd"), ("matter-antimatter J", "J"), ("charm / top", "ct"), ("strange / bottom", "sb"), ("mixing bottom-up", "Vub"), ("mixing bottom-charm", "Vcb"), ("mixing strange-up", "Vus")]; mdu = Lq["draws"][0]["median"]
for iu, (nu_, ku) in enumerate(lbu): axu[0].plot([mdu[ku]], [iu], "o", ms=8, color=A if iu < 4 else "#8a8f98")
axu[0].axvspan(1 / 3, 3, color="#e8eef6", zorder=0); axu[0].axvline(1, color="#444", lw=1); axu[0].set_xscale("log"); axu[0].set_xlim(.05, 20); axu[0].set_yticks(range(9)); axu[0].set_yticklabels([x[0] for x in lbu]); axu[0].invert_yaxis(); axu[0].set_xlabel("typical value / measured value"); axu[0].set_title("Superpartner loops as the only source\n(blue: zero without loops; band: within a factor 3)", fontsize=10)
ku = [r["k"] for r in Hy["rows"]]; axu[1].plot(ku, [r["deviation"] for r in Hy["rows"]], "o-", lw=2, ms=8, color=A); axu[1].axhline(Hy["inherited"][0], color=B2u, lw=2, ls="--"); axu[1].text(1.75, Hy["inherited"][0] + .03, "simple lengths of the last section", color="#333", fontsize=9); axu[1].set_ylim(0, .6); axu[1].set_xticks(ku); axu[1].set_xlabel("degree of the polynomials in the length rule"); axu[1].set_title("Error of the field equation, one test world\n(0 = solved)", fontsize=10)
for xu in axu: xu.spines[["top", "right"]].set_visible(False)
figu.tight_layout(); figu.savefig(H + "/fig_loops.pdf"); figu.savefig(H + "/fig_loops.png", dpi=130)
La = json.load(open(D8 + "/toe_pass13209_layers.json"))[0]; Pr = [x for x in json.load(open(D8 + "/toe_pass13209_predict.json")) if x["worst"] < 2.6]; figv, axv = plt.subplots(1, 2, figsize=(10.4, 4.6)); nmv = dict(ut="up / top", ct="charm / top", db="down / bottom", sb="strange / bottom", emu="electron / muon", mutau="muon / tau", Vus="mixing strange-up", Vcb="mixing bottom-charm", Vub="mixing bottom-up", J="matter-antimatter J", s12="neutrino mixing 12", s23="neutrino mixing 23", s13="neutrino mixing 13", r="neutrino mass steps", Vtd="mixing top-down", etau="electron / tau", btau="bottom / tau"); kv = list(La["pulls"])
axv[0].axvspan(-1, 1, color="#e8eef6", zorder=0); axv[0].axvline(0, color="#444", lw=1); axv[0].plot([La["pulls"][k] for k in kv], range(14), "o", ms=8, color=A); axv[0].set_xlim(-3, 3); axv[0].set_yticks(range(14)); axv[0].set_yticklabels([nmv[k] for k in kv]); axv[0].invert_yaxis(); axv[0].set_xlabel("distance from the typical copy world (in usual scatter)"); axv[0].set_title("Noisy copying: tens 6 copies, fives 1 copy\n(band: one usual scatter)", fontsize=10)
kw = ["ut", "db", "Vtd", "J", "ct", "sb", "Vus", "Vcb", "Vub", "mutau", "etau", "btau"]
for iv, k in enumerate(kw): yv = [p["row"][k] for p in Pr]; axv[1].plot([min(yv), max(yv)], [iv, iv], "-", lw=2, color="#9db8dc" if iv < 4 else "#c3c7cc"); axv[1].plot(yv, [iv] * len(yv), "o", ms=5, color=A if iv < 4 else "#7b8088")
axv[1].axvspan(1 / 3, 3, color="#e8eef6", zorder=0); axv[1].axvline(1, color="#444", lw=1); axv[1].set_xscale("log"); axv[1].set_xlim(.1, 10); axv[1].set_yticks(range(12)); axv[1].set_yticklabels([nmv[k] for k in kw]); axv[1].invert_yaxis(); axv[1].set_xlabel("value / measured value"); axv[1].set_title("Loops with computed mixing, eight runs\n(blue: zero without loops; band: within a factor 3)", fontsize=10)
for xv in axv: xv.spines[["top", "right"]].set_visible(False)
figv.tight_layout(); figv.savefig(H + "/fig_ages.pdf"); figv.savefig(H + "/fig_ages.png", dpi=130)
Nz, Sw, Bo = [json.load(open(D8 + "/toe_pass13210_%s.json" % k)) for k in ("noise", "swap", "bodies")]; figg, axg = plt.subplots(1, 3, figsize=(12.6, 4.2)); rg = np.linspace(6, 20.5, 100)
axg[0].plot(Nz["ball"][0][1:], Nz["ball"][1][1:], "o", ms=6, color=A, label="copying"); axg[0].plot(rg, [Sw["capacity"] / r + Sw["offset"] for r in rg], "-", lw=2, color="#e08a3c", alpha=.6, label="exchanging (fit)"); axg[0].set_xlabel("distance from a perfect memory (cells)"); axg[0].set_ylabel("lean of the bits towards it"); axg[0].set_title("The pull has the right shape", fontsize=10); axg[0].legend(frameon=False, fontsize=8)
cg = Bo["controls"]; lg = ["clock and ruler", "no clock", "no ruler", "neither", "nothing carried"]; vg = [Bo["drag"][-1][1] + Bo["drag"][-1][2] - 8] + [sum(cg[k][:2]) - 8 for k in ("no clock in the weight", "no ruler in the weight", "plain")] + [-8]; axg[1].barh(range(5), vg, height=.55, color=["#9db8dc"] + ["#c3c7cc"] * 4); axg[1].plot([0], [0], "o", ms=9, color=A); axg[1].axvline(0, color="#444", lw=1); axg[1].set_yticks(range(5)); axg[1].set_yticklabels(lg); axg[1].invert_yaxis(); axg[1].set_xlim(-10, 1.5); axg[1].set_xlabel("preferred-frame number (nature: 0)"); axg[1].set_title("A moving body: five rules tried, one works", fontsize=10)
for v, i in zip(vg, range(5)): axg[1].text(v - .15 if i else .35, i, "%.2f" % abs(v) if not i else "%.1f" % v, ha="right" if i else "left", va="center", fontsize=8, color="#333")
tg = [("light", 1.3, 499.), ("longest steps allowed", 9.9e5 * 3.156e7, 1.5e11 * 3.156e7), ("Planck steps", 6.4e36 * 3.156e7, 9.7e41 * 3.156e7)]
for i, (n, a, b) in enumerate(tg): axg[2].plot([a, b], [i, i], "-", lw=2, color="#c3c7cc"); axg[2].plot([a], [i], "o", ms=8, color=A, label="to the Moon" if not i else None); axg[2].plot([b], [i], "s", ms=8, color="#e08a3c", label="to the Sun" if not i else None)
axg[2].axvline(4.35e17, color="#444", lw=1, ls="--"); axg[2].text(1e18, .55, "age of the\nuniverse", fontsize=8, color="#333"); axg[2].set_xscale("log"); axg[2].set_xlim(1e-2, 1e53); axg[2].set_yticks(range(3)); axg[2].set_yticklabels([t[0] for t in tg]); axg[2].invert_yaxis(); axg[2].set_ylim(2.5, -.6); axg[2].set_xlabel("seconds until half of the pull has arrived"); axg[2].set_title("Random walks are far too slow", fontsize=10); axg[2].legend(frameon=False, fontsize=8, loc="upper right")
for xg in axg: xg.spines[["top", "right"]].set_visible(False)
figg.tight_layout(); figg.savefig(H + "/fig_copyworld.pdf"); figg.savefig(H + "/fig_copyworld.png", dpi=130)
