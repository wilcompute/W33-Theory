"""Pass 13199 E: can a symmetry explain the two missing terms of the paired class?  exact answer for ALL diagonal symmetries (finite or continuous).
 A diagonal symmetry gives the coordinate x_i the phase u_i, the cubics f_i the phase s - u_i, f_0 the phase s5, the quintic the phase q.  A term is allowed when its phase matches.
 Monomials that are present force integer linear relations; the group is the abelian group  Z^8 / relations  dual.  A missing term is EXPLAINED by symmetry only if its own relation is not an integer combination of the relations of the terms that stay.
 Besides the full class, sub-classes are tried: which further terms may be dropped (smooth, one Higgs pair, tables 1,0,1,1, one doublet kept) so that the two are explained?"""
import ast, itertools, json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13198_texture as X
import toe_pass13198_mix as M
import toe_pass13199_proton as L
def rel(t):
    """relation vector in (u0..u4, s, s5, q); u0 is the clock slot and is kept zero by the slice"""
    v = [0] * 8
    if t[0] == "A":                                                        # A_ik x_k sits in f_i : w(A_ik) + u_k = s - u_i
        for i, m in enumerate(t[2]): v[i] += m
        v[t[1][0]] += 1; v[t[1][1]] += 1; v[5] = -1
    elif t[0] == "c": v[:5] = t[1]; v[6] = -1
    else: v[:5] = t[1]; v[7] = -1
    return v
def hnf(R):
    """row echelon over the integers"""
    R = [list(map(int, r)) for r in R if any(r)]; o = []; c = 0
    while R and c < 8:
        while True:
            z = [r for r in R if r[c]]
            if len(z) <= 1: break
            p = min(z, key=lambda r: abs(r[c]))
            for r in R:
                if r is not p and r[c]: q = r[c] // p[c]; r[:] = [x - q * y for x, y in zip(r, p)]
        z = [r for r in R if r[c]]
        if z: o.append((c, z[0])); R.remove(z[0])
        R = [r for r in R if any(r)]; c += 1
    return o
def inside(h, v):
    v = list(map(int, v))
    for c, r in h:
        if v[c] % r[c]: return False
        q = v[c] // r[c]; v = [x - q * y for x, y in zip(v, r)]
    return not any(v)
def explained(keep, miss): h = hnf([rel(t) for t in keep]); return [not inside(h, rel(t)) for t in miss]
MISS = [("A", (1, 3), (0, 2, 0, 0, 0)), ("c", (0, 2, 0, 0, 1))]
def allt(): T, Q = X.terms(1); return T, [("q", m) for m in Q if m[0] == 0]
PURE = [[("A", (1, 3), (0, 2, 0, 0, 0)), ("q", (0, 5, 0, 0, 0))], [("c", (0, 0, 3, 0, 0)), ("q", (0, 0, 5, 0, 0))], [("A", (2, 3), (0, 0, 0, 2, 0)), ("q", (0, 0, 0, 5, 0))], [("q", (0, 0, 0, 0, 5))]]
def maximal(out, terms):
    """all maximal sets of terms, closed under integer combinations of relations, whose span contains none of out, and that do not vanish at any coordinate point (needed for smoothness)"""
    res = set(); seen = set(); clo = lambda K: (lambda h: None if any(inside(h, rel(t)) for t in out) else frozenset(t for t in terms if inside(h, rel(t))))(hnf([rel(t) for t in K]))
    def go(K):
        if K in seen: return
        seen.add(K); up = False
        for t in terms:
            if t not in K:
                c = clo(K | {t})
                if c is not None: up = True; go(c)
        if not up: res.add(K)
    for ch in itertools.product(*PURE):
        if any(t in out or t not in terms for t in ch): continue
        c = clo(frozenset(ch))
        if c is not None: go(c)
    return res, len(seen)
def smooth(K, seeds=(7, 8, 9)):
    """largest slack: R_7 = 0 for one choice of numbers is enough; failure is checked on three choices"""
    T, TQ = allt()
    for sd in seeds:
        r = X.build(1, {t for t in T if t not in K}, sd, {t[1] for t in TQ if t not in K} | {m for m in X.terms(1)[1] if m[0]})
        if all(r.c) and r.Q and r.dims(3) == [3] * 5 and not sum(r.dims(7)): return r
if __name__ == "__main__":
    T, TQ = allt(); allx = T + TQ; rest = [t for t in allx if t not in MISS]; o = dict(terms=[len(T), len(TQ)], full_class_explained=explained(rest, MISS))
    for nm, out in (("both", MISS), ("first only", MISS[:1]), ("second only", MISS[1:])):
        m, n = maximal(out, [t for t in allx if t not in out]); sm = [(K, r) for K in m for r in [smooth(K)] if r]; o[nm] = dict(closed_sets=n, maximal=len(m), smooth=len(sm), higgs=[H.spectrum(r)["higgs"] for K, r in sm], sizes=[len(K) for K, r in sm]); print(nm, o[nm], flush=True)
    r = smooth(frozenset(rest)); c = smooth(frozenset([("A", (1, 3), (0, 2, 0, 0, 0))]) | frozenset(allx)); o["control"] = dict(paired_class_smooth=bool(r), higgs=H.spectrum(r)["higgs"], everything_smooth=bool(c)); print(o["control"], o["full_class_explained"]); json.dump(o, open("../data/toe_pass13199_symm.json", "w"), indent=1)
