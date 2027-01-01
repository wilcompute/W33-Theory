"""Pass 13198 B: switch off single terms at random (no symmetry asked) and look for: smooth, exactly one Higgs pair, neutrino table zero, quark and lepton tables as full as possible.  sh 0 or 1."""
import json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_ring as A
import toe_pass13197_higgs as H
import toe_pass13197_quartic as Q
P = A.P
def build(sh, drop, seed, dropq=()):
    """drop: set of ('A', (i,k), monomial) or ('c', monomial)"""
    r = A.R(0, sh, seed); z = lambda i: {tuple(int(k == i) for k in range(5)): 1}
    for p in r.A: r.A[p] = {m: v for m, v in r.A[p].items() if ("A", p, m) not in drop}
    c = [F.sum_([F.mul(r.A[i, k], z(k)) if i < k else {x: -v % P for x, v in F.mul(r.A[k, i], z(k)).items()} for k in r.X if k != i]) for i in r.X]; r.c = [{k: v for k, v in f.items() if v} for f in c] + [{m: v for m, v in r.c[4].items() if ("c", m) not in drop}]; r.Q = {m: v for m, v in r.Q.items() if m not in dropq}; return r
def terms(sh): r = A.R(0, sh, 1); return [("A", p, m) for p in r.A for m in r.A[p]] + [("c", m) for m in r.c[4]], list(r.Q)
def table(r):
    h = H.spectrum(r)["higgs"]; o = []
    for c in (1, 2):
        if h[c] == 1 and h[3 - c] == 0:
            for hh in (c, 5 - c):
                for a in range(1, 5):
                    if 2 * a % 5 not in (hh, 5 - hh): o.append((a, hh, [F.rank(v[:, :, 0]) for v in H.tables(r, a, hh).values()]))
    return h, o
if __name__ == "__main__":
    part, sec = int(sys.argv[1]), float(sys.argv[2]); g = np.random.default_rng(100 + part); t0 = time.time(); o = {}; n = k = 0
    while time.time() - t0 < sec:
        sh = int(g.integers(0, 2)); T, TQ = terms(sh); p = g.uniform(.2, .75); drop = {t for t in T if g.random() < p}; dq = {t for t in TQ if g.random() < p and max(t) < 5}; r = build(sh, drop, 7, dq); n += 1
        if not all(r.c) or r.dims(3) != [3] * 5: continue
        h = [len(r.piece(6, c)[4]) for c in range(5)]
        if not any(h) or sum(r.dims(7)): continue
        k += 1; h, tb = table(r)
        for a, hh, t in tb:
            if t[1] == 0:
                key = str((sh, hh, a, t)); q = o.setdefault(key, dict(n=0, ex=[])); q["n"] += 1
                if len(q["ex"]) < 3: q["ex"].append(dict(sh=sh, drop=sorted(map(str, drop)), dq=sorted(map(str, dq)), kept=len(T) - len(drop)))
    json.dump(dict(n=n, k=k, o=o), open("C:/Users/wiljd/AppData/Local/Temp/tex_%d.json" % part, "w")); print(part, n, k, {a: b["n"] for a, b in o.items()})
