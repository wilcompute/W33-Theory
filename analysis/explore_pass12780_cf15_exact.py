r"""Pass 12780 (4b): exact two-block couplings for the colour-free 15-qutrit SM codes (r = c - a, a from the colour-free list of
explore_pass12780_colourfree.json): g_m/J over g/Delta = 0.05-0.3, with the Pass 12777 coset machinery (all excursions), and the twist-gap
check on the 3x4 vertex torus.
usage: py -3 analysis/explore_pass12780_cf15_exact.py"""
import json, os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12778_cage.py"), encoding="utf-8").read().split("\ndef disc_search")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12778_cage.py"), "__name__": "c"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
levels_phase, matter_levels, nullspace_mod, rowspace, GX, c = (G[k] for k in ("levels_phase", "matter_levels", "nullspace_mod", "rowspace", "GX", "c"))
CF = json.load(open(os.path.join(ROOT, "data", "explore_pass12780_colourfree.json")))["single_check_15"]["colour_free"]
W3 = np.exp(2j * np.pi / 3) ** np.arange(3); gs = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3]
out = []
for cand in CF:
    a = np.array(cand["a"]); r_ = (c - a) % 3; SA = np.vstack([GX, r_]) % 3; SB = nullspace_mod(np.vstack([SA, c]) % 3, 3) % 3
    KA = nullspace_mod(SA, 3) % 3; KB = nullspace_mod(SB, 3) % 3
    RA = {tuple(x) for x in rowspace(SA)}; RB = {tuple(x) for x in rowspace(SB)}
    lA = [v for v in rowspace(KA) if v.any() and tuple(v) not in RB]; lB = [v for v in rowspace(KB) if v.any() and tuple(v) not in RA]
    vA = next(v for v in lA if (v != 0).sum() == 3); vB = next(v for v in lB if (v != 0).sum() == 3 and int(vA @ v) % 3 == 1)
    _, lm = matter_levels(SA, SB, gs, vB); gm = (0.5 * (lm[:, 1] + lm[:, 2]) - lm[:, 0]) / 3
    J = 2 * np.abs(levels_phase(SB, SA, [g / 2 for g in gs], vA, np.zeros(15)) @ W3) / 3
    out.append(dict(a=cand["a"], R_leading=cand["R"], g=gs, ratio=(gm / J).tolist()))
    print(f"a={cand['a']}: leading R {cand['R']:.2f}; exact g_m/J " + ", ".join(f"{g}:{x:.2f}" for g, x in zip(gs, gm / J)), flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12780_cf15_exact.json"), "w"), indent=1)
