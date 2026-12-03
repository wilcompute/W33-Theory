r"""Pass 12780 (next 2): Z3 caging of the colour-free 15-qutrit SM code (extra check r = c - a, a = 2 e_0 + e_13 + e_14).  All its
minimal hopping representatives are gauge neutral, so SM holonomies cannot act; site Z3 phases can.  Exhaustive-start local search for the
best Z3 pattern on the leading class sum, then exact two-block g_m/|J| (Peierls phases) over g/Delta = 0.05-0.3.
usage: py -3 analysis/explore_pass12780_cf15_cage.py"""
import json, os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12778_cage.py"), encoding="utf-8").read()
G = {"__file__": os.path.join(HERE, "explore_pass12778_cage.py"), "__name__": "c"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src.split("\ngs = [0.05")[0], G)
levels_phase, matter_levels, nullspace_mod, rowspace, GX, c, amp, disc_search = (G[k] for k in ("levels_phase", "matter_levels", "nullspace_mod", "rowspace", "GX", "c", "amp", "disc_search"))
a = np.zeros(15, int); a[0] = 2; a[13] = 1; a[14] = 1
SA = np.vstack([GX, (c - a) % 3]) % 3; SB = nullspace_mod(np.vstack([SA, c]) % 3, 3) % 3
KA = nullspace_mod(SA, 3) % 3; KB = nullspace_mod(SB, 3) % 3
RA = {tuple(x) for x in rowspace(SA)}; RB = {tuple(x) for x in rowspace(SB)}
lA = [v for v in rowspace(KA) if v.any() and tuple(v) not in RB]; lB = [v for v in rowspace(KB) if v.any() and tuple(v) not in RA]
vA = next(v for v in lA if (v != 0).sum() == 3); vB = next(v for v in lB if (v != 0).sum() == 3 and int(vA @ v) % 3 == 1)
cA = [v for v in lA if (v != 0).sum() == 3 and int(vB @ v) % 3 == 1]
aA = np.array([float(amp(v, SA, scale=2)) for v in cA]); Sg = np.array([np.where(v == 1, 1, np.where(v == 2, -1, 0)) for v in cA], float)
sup = sorted(set(np.nonzero(np.abs(Sg).sum(0))[0])); rk = int(np.linalg.matrix_rank(Sg[1:] - Sg[0]))
W3 = np.exp(2j * np.pi / 3) ** np.arange(3); gs = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3]
_, lm = matter_levels(SA, SB, gs, vB); gm = (0.5 * (lm[:, 1] + lm[:, 2]) - lm[:, 0]) / 3
best = None
for seed in range(6):
    v, k = disc_search(aA, Sg, 15, sup, starts=200, seed=seed)
    J = 2 * np.abs(levels_phase(SB, SA, [g / 2 for g in gs], vA, 2 * np.pi * k / 3) @ W3) / 3
    if best is None or (gm / J)[3] > best["ratio"][3]: best = dict(k=k.tolist(), leading=float(v), J=J.tolist(), ratio=(gm / J).tolist())
J0 = 2 * np.abs(levels_phase(SB, SA, [g / 2 for g in gs], vA, np.zeros(15)) @ W3) / 3
out = dict(n_reps=len(cA), rank=rk, capacity=rk // 2, amps=aA.tolist(), leading_nophase=float(aA.sum()), ratio_nophase=(gm / J0).tolist(), best=best, g=gs)
print(f"colour-free 15: {len(cA)} reps (amps {np.round(aA,4).tolist()}), r={rk}, capacity {rk//2}; leading |C| {aA.sum():.4f} -> {best['leading']:.4f}", flush=True)
print("   exact no phase: " + ", ".join(f"{g}:{x:.2f}" for g, x in zip(gs, gm / J0)), flush=True)
print("   exact Z3 caged: " + ", ".join(f"{g}:{x:.3g}" for g, x in zip(gs, best["ratio"])), flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12780_cf15_cage.json"), "w"), indent=1)
