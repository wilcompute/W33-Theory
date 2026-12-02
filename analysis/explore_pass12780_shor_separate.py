r"""Pass 12780 (3b): separate two-block couplings for the qutrit Shor code (hopping = block phase): hopping-only exact J (Peierls phases on
the coset graph) and onsite-only exact g_m, with and without the Z3 caging pattern omega^j on block j.  Reference for the simultaneous model
(explore_pass12780_simultaneous.py): the difference isolates mixed matter-hopping effects on caging.
usage: py -3 analysis/explore_pass12780_shor_separate.py"""
import json, os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12778_cage.py"), encoding="utf-8").read().split("\ndef disc_search")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12778_cage.py"), "__name__": "c"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
levels_phase, matter_levels, nullspace_mod, rowspace = (G[k] for k in ("levels_phase", "matter_levels", "nullspace_mod", "rowspace"))
SZs = []
for b_ in range(3):
    for i in range(2):
        v = np.zeros(9, dtype=np.int64); v[3 * b_ + i] = 1; v[3 * b_ + i + 1] = 2; SZs.append(v)
SA = np.array(SZs) % 3; SB = np.array([[1, 1, 1, 2, 2, 2, 0, 0, 0], [0, 0, 0, 1, 1, 1, 2, 2, 2]]) % 3
KA = nullspace_mod(SA, 3) % 3; KB = nullspace_mod(SB, 3) % 3
RA = {tuple(x) for x in rowspace(SA)}; RB = {tuple(x) for x in rowspace(SB)}
lA = [v for v in rowspace(KA) if v.any() and tuple(v) not in RB]; lB = [v for v in rowspace(KB) if v.any() and tuple(v) not in RA]
vA = next(v for v in lA if (v != 0).sum() == 3); vB = next(v for v in lB if (v != 0).sum() == 3 and int(vA @ v) % 3 == 1)
W3 = np.exp(2j * np.pi / 3) ** np.arange(3); gs = [0.1, 0.15, 0.2, 0.25]
_, lm = matter_levels(SA, SB, gs, vB); gm = (0.5 * (lm[:, 1] + lm[:, 2]) - lm[:, 0]) / 3
cage = np.zeros(9); cage[3] = 2 * np.pi / 3; cage[6] = 4 * np.pi / 3
out = dict(g=gs, g_m=gm.tolist())
for lab, th in (("no phase", np.zeros(9)), ("Z3 caged", cage)):
    J = 2 * np.abs(levels_phase(SB, SA, [g / 2 for g in gs], vA, th) @ W3) / 3
    out[lab] = dict(J=J.tolist(), ratio=(gm / J).tolist())
    print(f"separate [{lab}]: " + ", ".join(f"g={g}: g_m {a:.4e} J {b:.3e} ratio {a/b:.3g}" for g, a, b in zip(gs, gm, J)), flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12780_shor_separate.json"), "w"), indent=1)
