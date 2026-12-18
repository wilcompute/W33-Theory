"""Pass 12981, parts 2-5.
 (1) The bulk 27^3 coupling vanishes (parallel track, TOE_20261218_BULK_AND_FLUX.md).  Extension here: the exact Z3 rotation of T^2 alone is an R symmetry.  Bulk 27s are neutral,
     W has charge -1, sigma-twisted states have R3 = -1/3, sigma^2-twisted -2/3: 27^3 T_sigma^a T_sigma2^b needs a + 2b = 3 mod 9, i.e. (a,b) = (1,1), (3,0), ...: forbidden to ALL orders
     in bulk fields, and first possible with two or three singlets from the sigma fixed loci.  The singlets must be neutral in total under all 16 Cartan directions.
     Which explicit pairs have such singlets?  Chirality on a curve = degree of L^lambda N^(osc) (both oscillator orientations s tried).
 (2) where the three families live: bulk form versus the nine A2 points.   (3) sizes: heterotic string coupling with one large torus.
 (4) the 6048 good classes inside K12: classes modulo (1 - tau), symmetry orbits.   (5) step-back audit numbers."""
import itertools, json, math, os, io, contextlib
from collections import Counter, defaultdict
from fractions import Fraction as F
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
G = {"__file__": os.path.join(ROOT, "analysis", "x.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(ROOT, "analysis", "toe_pass12981_spectrum.py"), encoding="utf-8").read().split("P = pairs(8, 1)")[0], G)
pairs, local, coset, su3, SH, idx, store, shells, K, r6, T = (G[k] for k in ("pairs", "local", "coset", "su3", "SH", "idx", "store", "shells", "K", "r6", "T")); M = K["M"]
def degree_ok(k, q):
    """curve condition of toe_pass12981_curves.py"""
    (dv, cv, _), (dh, ch, _) = local(k), local(q)
    for x in cv[0]:
        t = 0
        for d, c in ((dv, cv), (dh, ch)): z = [int(a[x]) for a in c]; z[2] -= sum(z); t += sum(a * int(b[idx[x]]) for a, b in zip(z, d))
        if t % 3 != 2: return False
    return True
good_pairs = []; sd = 11
while len(good_pairs) < 40: good_pairs += [p for p in pairs(20, sd) if degree_ok(*p)]; sd += 1
good_pairs = good_pairs[:40]
def singlets(k, q, S, s):
    """(sigma states, sigma^2 states): dict weight (16 ints, 3 lambda x2) -> list of (locus, multiplicity)"""
    (dv, cv, pv), (dh, ch, ph) = local(k), local(q); A, Bb = defaultdict(list), defaultdict(list)
    for p in pv[0]:
        vis, hid = coset(su3([d[p] for d in pv])), coset(su3([d[p] for d in ph]) + S)
        for nv, vv in vis.items():
            for tot, m in ((12, 1), (6, 3)):
                for lv, lh in itertools.product(vv, hid.get(tot - nv, ())): A[tuple(lv) + tuple(lh)].append((("pt",) + tuple(p), m))
    for x in cv[0]:
        vis, hid = coset(su3([d[x] for d in cv])), coset(su3([d[x] for d in ch]) + S); D = np.array([d[idx[x]] for d in dv]), np.array([d[idx[x]] for d in dh])
        for nv, vv in vis.items():
            for N, osc in ((14, (0,)), (8, (s, 0)), (2, (2 * s, s, 0, -s, 0))):
                for lv, lh in itertools.product(vv, hid.get(N - nv, ())):
                    d0 = F(int(lv[:3] @ D[0] + lh[:3] @ D[1]), 6) + F(1, 3)
                    for o in osc:
                        dg = d0 - 2 * o; assert dg.denominator == 1; w = tuple(lv) + tuple(lh)
                        if dg > 0: A[w].append((x, int(dg)))
                        if dg < 0: Bb[tuple(-np.array(w))].append((x, int(-dg)))
    return A, Bb
rows = []
for s in (1, -1):
    c11 = c30 = 0; nl = Counter(); P = good_pairs
    for i, (k, q) in enumerate(P):
        A, Bb = singlets(k, q, SH[i % len(SH)][0], s); opp = [w for w in A if tuple(-np.array(w)) in Bb]; c11 += bool(opp); nl[len({(a[0], b[0]) for w in opp for a in A[w] for b in Bb[tuple(-np.array(w))]})] += 1
        ws = list(A); st = set(ws); tri = any(tuple(-np.array(a) - np.array(b)) in st for a, b in itertools.combinations_with_replacement(ws[:400], 2)); c30 += tri
        if s == 1 and i == 0: rows = [len(A), len(Bb)]
    res[f"osc {s}"] = dict(pairs=len(P), with_T_Tbar=c11, with_T3=c30, loci_pairs_histogram={str(a): b for a, b in sorted(nl.items())}); print(f"(1) oscillator orientation {s}: of {len(P)} consistent models, {c11} have opposite singlets (27^3 T T'), {c30} have neutral triples (27^3 T^3); number of locus pairs {dict(sorted(nl.items()))}")
res["singlet_weights_first_model"] = rows
assert all((a + 2 * b) % 9 == 3 for a, b in ((1, 1), (3, 0))) and all((a + 2 * b) % 9 != 3 for a, b in ((0, 0), (1, 0), (0, 1), (2, 0), (0, 2)))
# (2) local norms of L at the nine A2 points: L restricted to span(A_ij, B_ij); all of L sits there because L is tau-coinvariant
C2 = np.linalg.inv(np.array([[-2., 1], [1, -2]])); pat = Counter(); tot_ok = True
for k, *_ in store[10]:
    d = np.array(k); n = []
    for i, j in itertools.product(range(3), repeat=2): v = d[[idx[("A", i, j)], idx[("B", i, j)]]]; n.append(round(float(-v @ C2 @ v) * 3))
    tot_ok &= sum(n) == 30; nt = sum(1 for x in n if x % 6); pat[nt, tuple(sorted(n, reverse=True))] += 1
assert tot_ok; res["local_norms_x3"] = {str(k): v for k, v in pat.items()}; bulk = sum(v for (nt, _), v in pat.items() if nt == 9)
print("(2) -L^2 = 10 is carried entirely by the nine A2 points. Patterns (nontrivial points, 3 x local norms): ", dict(pat)); print("    with one delocalised family (all nine points nontrivial):", bulk, "of", len(store[10]), "; with all three families localised:", len(store[10]) - bulk); res["one_bulk_two_local"] = bulk
# (3)
aU, MPl, MU = 1 / 46.2, 1.2209e19, 2e16; Ms = MPl * math.sqrt(aU) / 2; Rls = Ms / MU
for lab, vK in (("K3 at string size", 1.), ("K3 twice string size", 16.)):
    gs2 = aU * 2 * Rls ** 2 * vK / 3; res[f"string coupling, {lab}"] = gs2; print(f"(3) {lab}: M_s {Ms:.1e} GeV, R/l_s {Rls:.0f}, heterotic g_s^2 ~ {gs2:.0f}")
aBL = None; res["hidden_ratio_needed"] = 2.5 / 46.2
# (4)
rg = np.random.default_rng(2); S4 = shells[4]; vv = np.array(list(S4.values())); dg = np.array(list(S4.keys()))
while True:                                                                          # a Z-basis of K12 (Gram determinant 3^6) among minimal vectors
    pick = rg.choice(len(vv), 12, replace=False); Gm = -(vv[pick] @ dg[pick].T)
    if round(abs(np.linalg.det(Gm.astype(float)))) == 729: break
Gi = np.linalg.inv(Gm.astype(float)); crd = lambda degs: np.rint(-(degs @ vv[pick].T) @ Gi).astype(int)     # coordinates from degree vectors
Om = crd(dg[pick][:, np.argsort(T)]); D1 = np.eye(12, dtype=int) - Om                # rows: (1 - tau) basis
N = (D1 % 3); fun = [f for f in itertools.product(range(3), repeat=12) if f[0] in (0, 1) and not (N @ np.array(f) % 3).any()] if False else None
def nullspace3(A):
    A = A.copy() % 3; r = 0; piv = []
    for c in range(A.shape[1]):
        q = next((i for i in range(r, len(A)) if A[i, c]), None)
        if q is None: continue
        A[[r, q]] = A[[q, r]]; A[r] = A[r] * A[r, c] % 3
        for i in range(len(A)):
            if i != r: A[i] = (A[i] - A[i, c] * A[r]) % 3
        piv.append(c); r += 1
    out = []
    for f in (c for c in range(A.shape[1]) if c not in piv):
        x = np.zeros(A.shape[1], int); x[f] = 1
        for i, c in enumerate(piv): x[c] = -A[i, f] % 3
        out.append(x)
    return np.array(out)
Fn = nullspace3(N); assert Fn.shape[0] == 6                                           # K12/(1-tau)K12 = F3^6
cl = lambda degs: [tuple(r) for r in crd(degs) @ Fn.T % 3]
allk = np.array(list(shells[10])); gk = np.array([k for k, *_ in store[10]]); ca, cg = Counter(cl(allk)), Counter(cl(gk))
res["classes"] = dict(total_classes=729, hit_by_norm10=len(ca), hit_by_good=len(cg), norm10_per_class=sorted(Counter(ca.values()).items()), good_per_class=sorted(Counter(cg.values()).items()), good_is_union_of_classes=all(cg[c] == ca[c] for c in cg)); print("(4) K12/(1-tau)K12 = F3^6:", res["classes"])
# geometric symmetry orbits: affine maps of (i,j) commuting with tau up to inverse, and the exchange of the two factors
def act(f, swap):
    p = np.zeros(24, int)
    for key_, v in idx.items():
        if key_[0] in "FG": i = key_[1]; a = f(i, 0)[0] if key_[0] == "F" else f(0, i)[1]; p[v] = idx[(("G" if key_[0] == "F" else "F") if swap else key_[0], a)]
        else: a, b = f(key_[1], key_[2]); p[v] = idx[(("B" if key_[0] == "A" else "A"), b, a) if swap else (key_[0], a, b)]
    return p
gp = [act(lambda i, j, e=e, x=x, y=y: ((e * i + x) % 3, (e * j + y) % 3), sw) for e in (1, -1) for x in range(3) for y in range(3) for sw in (False, True)]
for g in gp: assert (M[np.ix_(g, g)] == M).all()
S_ = {k for k, *_ in store[10]}; orb = Counter(); left = set(S_)
while left:
    k = next(iter(left)); o = {tuple(np.array(k)[g]) for g in gp} | {tuple(-np.array(k)[g]) for g in gp}; orb[len(o & S_)] += 1; left -= o
res["orbits"] = dict(geometric_group_order=len(gp), orbits=sum(orb.values()), sizes=dict(orb)); print("    orbits of the 6048 under the geometric symmetries of the 24 curves (order 36, and sign):", res["orbits"])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12981_yukawa.json"), "w"), indent=1, default=str)
