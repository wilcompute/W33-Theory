r"""Pass 12780 (4): colour filtering as a design rule.  Which SM-labelled balanced codes have NO coloured hopping representatives, and how
small can they be?  (i) All 15-qutrit single-check extensions r = c - a (weight-3 a with a.h = 1 mod 3 on the four holomorphic triples,
both distances 3; the other track's 68-candidate family): hopping class size, coloured/neutral split, class-sum R.  (ii) The 57 two-piece
ancilla splits (16 qutrits) that keep all four holomorphic invariants (Pass 12778 frontier): same.  A colour-free code has every minimal
hopping representative gauge neutral -- its J is already the irreducible triality-allowed floor.
usage: py -3 analysis/explore_pass12780_colourfree.py"""
import json, os, io, contextlib, itertools
import numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12778_frontier.py"), encoding="utf-8").read().split("def evaluate")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12778_frontier.py"), "__name__": "q"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
inner = G["G"]; deep = inner.get("GG", {})
look = lambda k: G.get(k, inner.get(k, deep.get(k)))
gadget, holv, rr, GX, c, amp, nullspace_mod, rowspace = (look(k) for k in ("gadget", "holv", "r", "GX", "c", "amp", "nullspace_mod", "rowspace"))
assert GX is not None and c is not None and nullspace_mod is not None
bsrc = open(os.path.join(HERE, "explore_pass12777_baryon.py"), encoding="utf-8").read().split("mons = []")[0]
B = {"__file__": os.path.join(HERE, "explore_pass12777_baryon.py"), "__name__": "y"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(bsrc, B)
q = B["q"]


def analyse(SA, SB):
    KA = nullspace_mod(SA % 3, 3) % 3; KB = nullspace_mod(SB % 3, 3) % 3
    RA = {tuple(x) for x in rowspace(SA)}; RB = {tuple(x) for x in rowspace(SB)}
    lA = [v for v in rowspace(KA) if v.any() and tuple(v) not in RB]; lB = [v for v in rowspace(KB) if v.any() and tuple(v) not in RA]
    dA = int(min((v != 0).sum() for v in lA)); dB = int(min((v != 0).sum() for v in lB))
    if dA != 3 or dB != 3:
        return dict(dA=dA, dB=dB)
    vA = next(v for v in lA if (v != 0).sum() == dA); vB = next(v for v in lB if (v != 0).sum() == dB and int(vA @ v) % 3 == 1)
    cA = [v for v in lA if (v != 0).sum() == dA and int(vB @ v) % 3 == 1]; cB = [v for v in lB if (v != 0).sum() == dB and int(vA @ v) % 3 == 1]
    aA = np.array([float(amp(v, SA, scale=2)) for v in cA]); Cm = float(sum(amp(v, SB) for v in cB))
    S15 = np.array([np.where(v == 1, 1, np.where(v == 2, -1, 0)) for v in cA])[:, :15]
    coloured = np.abs(S15 @ q[:, 2:]).sum(1) > 1e-9
    return dict(dA=dA, dB=dB, n_hop=len(cA), n_coloured=int(coloured.sum()), C_J=float(aA.sum()), C_J_neutral=float(aA[~coloured].sum()), C_m=Cm, R=Cm / float(aA.sum()))


def single(a):
    r_ = (c - np.array(a)) % 3; SA = np.vstack([GX, r_]) % 3; SB = nullspace_mod(np.vstack([SA, c]) % 3, 3) % 3
    return dict(a=list(map(int, a)), **analyse(SA, SB))


def split(parts):
    SX, SZ, _ = gadget(parts); return dict(parts=parts, **analyse(SX, SZ))


if __name__ == "__main__":
    cands = []
    for sup in itertools.combinations(range(15), 3):
        for vals in itertools.product((1, 2), repeat=3):
            a = np.zeros(15, int); a[list(sup)] = vals
            if all(int(a @ h) % 3 == 1 for h in holv): cands.append(a.tolist())
    F = json.load(open(os.path.join(ROOT, "data", "explore_pass12778_frontier.json")))
    keep4 = [b["parts"] for b in F["all_bipartitions"] if b.get("h") == 4]
    print(f"{len(cands)} weight-3 'a' candidates pairing 1 with all holomorphic triples; {len(keep4)} keep-4 bipartitions", flush=True)
    with Pool(8) as P:
        S = P.map(single, cands); T = P.map(split, keep4)
    out = {}
    for lab, rows in (("single_check_15", S), ("ancilla_split_16", T)):
        ok = [x for x in rows if x.get("dA") == 3 and x.get("dB") == 3]
        free = [x for x in ok if x["n_coloured"] == 0]
        best = max(ok, key=lambda x: x["R"]) if ok else None
        out[lab] = dict(n_total=len(rows), n_distance3=len(ok), n_colour_free=len(free), colour_free=free[:20],
                        best=best, coloured_hist={str(k): sum(1 for x in ok if x["n_coloured"] == k) for k in sorted({x["n_coloured"] for x in ok})})
        print(f"{lab}: {len(ok)}/{len(rows)} with distances (3,3); colour-free {len(free)}; coloured-count histogram {out[lab]['coloured_hist']}", flush=True)
        if free:
            fb = max(free, key=lambda x: x["R"]); print(f"   best colour-free: R {fb['R']:.2f}, hop reps {fb['n_hop']}, {fb.get('a', fb.get('parts'))}", flush=True)
        if best: print(f"   best overall: R {best['R']:.2f}, hop reps {best['n_hop']}, coloured {best['n_coloured']}", flush=True)
        # R vs coloured fraction correlation
        if ok:
            xs = np.array([x["n_coloured"] / x["n_hop"] for x in ok]); ys = np.array([x["R"] for x in ok])
            out[lab]["corr_coloured_fraction_vs_R"] = float(np.corrcoef(xs, ys)[0, 1]) if len(ok) > 2 else None
            print(f"   corr(coloured fraction, R) = {out[lab]['corr_coloured_fraction_vs_R']}", flush=True)
    json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12780_colourfree.json"), "w"), indent=1)
