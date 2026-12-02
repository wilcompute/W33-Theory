r"""Pass 12780 (1): the minimal non-gauge phase set.  SM holonomies cannot touch the gauge-neutral hopping core (LLe^c, LQd^c, LQ-bar u-bar^c:
identical SM charges).  On top of any SM-charge holonomy (span of 6Y, 2T3, colour Cartans, 3B, L, 1 mod 3), add Z3 phases on s individual
sites; for s = 0..5 find exhaustively the smallest leading |C_J|.  Codes: balanced 15-qutrit (16 reps) and original (25 reps).
usage: py -3 analysis/explore_pass12780_minphase.py"""
import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12778_cage.py"), encoding="utf-8").read().split("\ndef disc_search")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12778_cage.py"), "__name__": "c"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
nullspace_mod, rowspace, GX, r, c, amp = (G[k] for k in ("nullspace_mod", "rowspace", "GX", "r", "c", "amp"))
bsrc = open(os.path.join(HERE, "explore_pass12777_baryon.py"), encoding="utf-8").read().split("mons = []")[0]
B = {"__file__": os.path.join(HERE, "explore_pass12777_baryon.py"), "__name__": "y"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(bsrc, B)
q, B3, Lnum, names = B["q"], B["B3"], B["Lnum"], B["names"]
basis = np.column_stack([np.round(6 * q[:, 0]), np.round(2 * q[:, 1])] + [np.round(q[:, j]) for j in range(2, q.shape[1])] + [B3, Lnum, np.ones(15)]).astype(int) % 3
W3 = np.exp(2j * np.pi / 3) ** np.arange(3)
hol = np.array([(basis @ np.array(co)) % 3 for co in itertools.product(range(3), repeat=basis.shape[1])])    # all 3^8 holonomy patterns
hol = np.unique(hol, axis=0)
out = {}
for name, SA in (("balanced15", np.vstack([GX, r]) % 3), ("original", GX % 3)):
    SB = nullspace_mod(np.vstack([SA, c]) % 3, 3) % 3
    KA = nullspace_mod(SA, 3) % 3; KB = nullspace_mod(SB, 3) % 3
    RA = {tuple(x) for x in rowspace(SA)}; RB = {tuple(x) for x in rowspace(SB)}
    lA = [v for v in rowspace(KA) if v.any() and tuple(v) not in RB]; lB = [v for v in rowspace(KB) if v.any() and tuple(v) not in RA]
    dA = min((v != 0).sum() for v in lA); dB = min((v != 0).sum() for v in lB)
    vA = next(v for v in lA if (v != 0).sum() == dA); vB = next(v for v in lB if (v != 0).sum() == dB and int(vA @ v) % 3 == 1)
    cA = [v for v in lA if (v != 0).sum() == dA and int(vB @ v) % 3 == 1]
    aA = np.array([float(amp(v, SA, scale=2)) for v in cA]); Sg = np.array([np.where(v == 1, 1, np.where(v == 2, -1, 0)) for v in cA]) % 3
    base = (Sg @ hol.T) % 3                                       # (reps, holonomies)
    res = []
    for s in range(0, 6):
        best = (abs(aA.sum()), None)
        for sites in itertools.combinations(range(15), s):
            if s == 0:
                vals = abs((aA[:, None] * W3[base]).sum(0)); j = int(np.argmin(vals))
                if vals[j] < best[0]: best = (float(vals[j]), dict(sites=[], vals=[], holonomy=hol[j].tolist()))
                break
            Ssub = Sg[:, list(sites)]
            for vv in itertools.product((1, 2), repeat=s):
                extra = (Ssub @ np.array(vv)) % 3
                vals = abs((aA[:, None] * W3[(base + extra[:, None]) % 3]).sum(0)); j = int(np.argmin(vals))
                if vals[j] < best[0]: best = (float(vals[j]), dict(sites=[names[i] + f"#{i}" for i in sites], vals=list(vv), holonomy=hol[j].tolist()))
        res.append(dict(s=s, C=best[0], suppression=float(aA.sum() / best[0]), detail=best[1]))
        print(f"{name}: s={s} extra site phases -> best |C_J| {best[0]:.4f} ({aA.sum()/best[0]:.1f}x)  {best[1]['sites'] if best[1] else ''}", flush=True)
    out[name] = dict(C_nophase=float(aA.sum()), rows=res)
    json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12780_minphase.json"), "w"), indent=1)
