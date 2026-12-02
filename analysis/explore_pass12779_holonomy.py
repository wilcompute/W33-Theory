r"""Pass 12779 (new): can the caging phases be an SM gauge holonomy?  Link-drive Z3 patterns restricted to the span of the sites' SM charges
(6Y, 2T3, colour Cartans, 3B, L, 1) mod 3 -- i.e. an Aharonov-Bohm phase of a background SM (or B, L) gauge field threading the vertex.
Exhaustive over the 3^8 holonomy patterns for the balanced 15-qutrit code: best leading |C_J| and the exact two-block g_m/|J| for it,
compared with the unrestricted Z3 optimum (7/240).
usage: py -3 analysis/explore_pass12779_holonomy.py"""
import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12778_cage.py"), encoding="utf-8").read().split("\ndef disc_search")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12778_cage.py"), "__name__": "c"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
levels_phase, matter_levels, nullspace_mod, rowspace, GX, r, c, amp = (G[k] for k in ("levels_phase", "matter_levels", "nullspace_mod", "rowspace", "GX", "r", "c", "amp"))
bsrc = open(os.path.join(HERE, "explore_pass12777_baryon.py"), encoding="utf-8").read().split("mons = []")[0]
B = {"__file__": os.path.join(HERE, "explore_pass12777_baryon.py"), "__name__": "y"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(bsrc, B)
q, B3, Lnum = B["q"], B["B3"], B["Lnum"]
basis = np.column_stack([np.round(6 * q[:, 0]), np.round(2 * q[:, 1])] + [np.round(q[:, j]) for j in range(2, q.shape[1])] + [B3, Lnum, np.ones(15)]).astype(int) % 3
labels = ["6Y", "2T3"] + [f"colour{j}" for j in range(q.shape[1] - 2)] + ["3B", "L", "1"]
SA = np.vstack([GX, r]) % 3; SB = nullspace_mod(np.vstack([SA, c]) % 3, 3) % 3
KA = nullspace_mod(SA, 3) % 3; KB = nullspace_mod(SB, 3) % 3
RA = {tuple(x) for x in rowspace(SA)}; RB = {tuple(x) for x in rowspace(SB)}
lA = [v for v in rowspace(KA) if v.any() and tuple(v) not in RB]; lB = [v for v in rowspace(KB) if v.any() and tuple(v) not in RA]
vA = next(v for v in lA if (v != 0).sum() == 3); vB = next(v for v in lB if (v != 0).sum() == 3 and int(vA @ v) % 3 == 1)
cA = [v for v in lA if (v != 0).sum() == 3 and int(vB @ v) % 3 == 1]
aA = np.array([float(amp(v, SA, scale=2)) for v in cA]); Sg = np.array([np.where(v == 1, 1, np.where(v == 2, -1, 0)) for v in cA]) % 3
W3 = np.exp(2j * np.pi / 3) ** np.arange(3)
vals = sorted(((abs((aA * W3[(Sg @ ((basis @ np.array(co)) % 3)) % 3]).sum()), co) for co in itertools.product(range(3), repeat=basis.shape[1])), key=lambda x: x[0])
best_val, co = vals[0]; k = (basis @ np.array(co)) % 3
gs = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3]
_, lm = matter_levels(SA, SB, gs, vB); gm = (0.5 * (lm[:, 1] + lm[:, 2]) - lm[:, 0]) / 3
J = 2 * np.abs(levels_phase(SB, SA, [g / 2 for g in gs], vA, 2 * np.pi * k / 3) @ W3) / 3
out = dict(best_leading_CJ=best_val, unphased=float(aA.sum()), global_Z3_min=7 / 240, holonomy={l: int(x) for l, x in zip(labels, co) if x},
           pattern=k.tolist(), reachable_values=sorted(set(round(v, 6) for v, _ in vals)), g=gs, ratio=(gm / J).tolist())
print(f"best SM-holonomy |C_J| {best_val:.5f} ({aA.sum()/best_val:.1f}x suppression; holonomy {out['holonomy']}); exact g_m/|J|: "
      + ", ".join(f"{g}:{x:.2f}" for g, x in zip(gs, gm / J)), flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12779_holonomy.json"), "w"), indent=1)
