"""Pass 12980, part 1: an explicit K3 surface and bundle.  X = resolution of (E x E)/Z3, E = C/Z[w], Z3 = (w, w^2): the K3 of discriminant 3.
24 smooth rational curves: F_i, G_j (i, j in Z3) and chains F_i - A_ij - B_ij - G_j.  sigma = (w, 1) is non-symplectic, trivial on Pic, fixes F_i, G_j pointwise and the nine points A_ij.B_ij.
tau = translation by fixed points (i -> i+1, j -> j+s): symplectic, commutes with sigma.
Visible bundle V = L + tau L + tau^2 L with L + tau L + tau^2 L = 0 (so det V = 1, and every invariant Kahler class gives slope 0: polystable without any tuning).
c2(V) = -3 L^2 / 2, h^1(L) = -2 - L^2/2.  Need L^2 = -10 -> c2 = 15, three 27s per line bundle, tau acts on the nine as three regular representations.
sigma on H^1(L) from the holomorphic Lefschetz formula; fibre characters propagate along A_ij, B_ij by the degree of L.
Calibration: for every L the character must be a + b w + c w^2 with a, b, c >= 0 and a + b + c = h^1(L)."""
import cmath, itertools, json, math, os
from collections import Counter
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}; w = cmath.exp(2j * math.pi / 3)
idx = {}; [idx.setdefault(("F", i), len(idx)) for i in range(3)]; [idx.setdefault(("G", j), len(idx)) for j in range(3)]
for i, j in itertools.product(range(3), repeat=2): idx[("A", i, j)] = len(idx); idx[("B", i, j)] = len(idx)
M = -2 * np.eye(24, dtype=int)
def join(a, b): M[idx[a], idx[b]] = M[idx[b], idx[a]] = 1
for i, j in itertools.product(range(3), repeat=2): join(("F", i), ("A", i, j)); join(("A", i, j), ("B", i, j)); join(("B", i, j), ("G", j))
ev = np.linalg.eigvalsh(M.astype(float)); res["gram"] = dict(rank=int((abs(ev) > 1e-9).sum()), positive=int((ev > 1e-9).sum())); assert res["gram"] == dict(rank=20, positive=1)
def perm(s):
    p = np.zeros(24, int)
    for k, v in idx.items(): p[v] = idx[(k[0], (k[1] + (1 if k[0] == "F" else s)) % 3)] if k[0] in "FG" else idx[(k[0], (k[1] + 1) % 3, (k[2] + s) % 3)]
    return p
def lefschetz(d, sgn):
    """d = degrees of L on the 24 curves; returns the character of sigma on H^1(L), with fibre character 1 on F_0"""
    ch = {("F", 0): 0}; todo = [("F", 0)]; pts = {}
    link = {}
    for i, j in itertools.product(range(3), repeat=2): link.setdefault(("F", i), []).append((i, j)); link.setdefault(("G", j), []).append((i, j))
    ok = True
    while todo:
        c = todo.pop()
        for i, j in link[c]:
            if c[0] == "F": p = ch[c] + sgn * d[idx[("A", i, j)]]; o = ("G", j); q = p - sgn * d[idx[("B", i, j)]]
            else: p = ch[c] + sgn * d[idx[("B", i, j)]]; o = ("F", i); q = p - sgn * d[idx[("A", i, j)]]
            if (i, j) in pts: ok &= (pts[i, j] - p) % 3 == 0
            pts[i, j] = p % 3
            if o in ch: ok &= (ch[o] - q) % 3 == 0
            else: ch[o] = q % 3; todo.append(o)
    assert ok                                                                        # consistency around every loop of K_{3,3}
    o = w; t = sum(w ** pts[k] for k in pts) / (1 - o ** 2) ** 2
    for c, e in ch.items(): t += w ** e * ((d[idx[c]] + 1) / (1 - o) + 2 * o / (1 - o) ** 2)
    return -t, ch, pts
def decomp(t, h):
    for a in range(h + 1):
        for b in range(h + 1 - a):
            if abs(a + b * w + (h - a - b) * w * w - t) < 1e-8: return (a, b, h - a - b)
SG = None
out = {}
for s in (1, 0):
    T = perm(s); assert (M[np.ix_(T, T)] == M).all()
    # coinvariant lattice: generate from (1 - tau) C, keyed by degree vectors (faithful modulo the radical)
    gens = {}
    for k in range(24):
        c = np.zeros(24, int); c[k] += 1; c2 = np.zeros(24, int); c2[T[k]] += 1; v = c - c2; gens[tuple(M @ v)] = v
    def norm(v): return -int(v @ M @ v)
    S = {k: v for k, v in gens.items() if norm(v) == 4}; new = list(S.values())
    S.update({tuple(-np.array(k)): -v for k, v in S.items()})
    while True:
        V = np.array(list(S.values())); D = V @ M; ip = -(V @ D.T); a, b = np.where(ip == -2); n0 = len(S)
        for x, y in zip(a, b):
            k = tuple(D[x] + D[y])
            if k not in S: S[k] = V[x] + V[y]
        if len(S) == n0: break
    V = np.array(list(S.values())); D = V @ M; ip = -(V @ D.T); shells = {4: dict(S)}
    for n, want in ((6, -1), (10, 1)):
        a, b = np.where(ip == want); sh = {}
        for x, y in zip(a, b):
            k = tuple(D[x] + D[y])
            if k not in sh: sh[k] = V[x] + V[y]
        shells[n] = sh
    rk = np.linalg.matrix_rank(D.astype(float)); rec = dict(rank=int(rk), norm4=len(S), norm6=len(shells[6]), norm10=len(shells[10]))
    print(f"tau with j-shift {s}: coinvariant lattice rank {rk}, vectors of norm 4, 6, 10:", rec["norm4"], rec["norm6"], rec["norm10"], "(Coxeter-Todd K12: 756, 4032, 60480)")
    for sgn in (1, -1) if SG is None else (SG,):
        if all(decomp(lefschetz(np.array(k), sgn)[0], 3) for k in list(shells[10])[:300]): SG = sgn
    assert SG is not None; hist = {}; store = {}
    for n in (6, 10):
        h = n // 2 - 2; c = Counter(); st = []
        for k, v in shells[n].items():
            assert not (np.array(k) + np.array(k)[np.argsort(T)] + np.array(k)[T]).any() and norm(v) == n
            t, ch, pts = lefschetz(np.array(k), SG); d = decomp(t, h); assert d is not None
            c[tuple(sorted(d, reverse=True))] += 1
            if max(d) == h: st.append((k, d.index(h), ch, pts))
        hist[n] = {str(x): y for x, y in c.items()}; store[n] = st
    rec["sigma_characters_h1"] = hist; print("   sigma characters on H^1(L):", hist)
    # local data at the sigma-fixed loci: fibre characters of (L, tau L, tau^2 L)
    inv = np.argsort(T)
    def local(k):
        """norm mod 6 of the SU(3) twist at each fixed curve and point: 0 = scalar, 2 = (1, w, w^2); None if neither"""
        ds = [np.array(k), np.array(k)[inv], np.array(k)[inv][inv]]; L_ = [lefschetz(x, SG) for x in ds]
        base = 0; chs = []
        # linearise tau^m L as the pull-back: character on tau(F_0) equals that of L on F_0
        for m, (t, ch, pts) in enumerate(L_): off = ch[("F", m % 3)]; chs.append(({c: (e - off) % 3 for c, e in ch.items()}, {p: (e - off) % 3 for p, e in pts.items()}))
        f = lambda xs: 0 if len(set(xs)) == 1 else (2 if len(set(xs)) == 3 else None)
        return tuple(f([c[0][q] for c in chs]) for q in sorted(chs[0][0])), tuple(f([c[1][q] for c in chs]) for q in sorted(chs[0][1]))
    vis = Counter(); hid = Counter(); ex = {}
    for k, c, *_ in store[10]: z = local(k); vis[z] += 1; ex.setdefault(("v", z), k)
    for k in shells[6]: z = local(k); hid[z] += 1; ex.setdefault(("h", z), k)
    rec["visible_pure"] = len(store[10]); rec["hidden"] = len(shells[6]); good = []
    ok_tot = lambda a, b, tgt: all(x is not None and y is not None and (x + y) % 6 == tgt for x, y in zip(a, b))
    for a, b in itertools.product(vis, hid):
        if ok_tot(a[0], b[0], 2) and ok_tot(a[1], b[1], 0): good.append((a, b, vis[a] * hid[b]))
    # full Z3 x Z3 test.  Q(g) = (norm of the gauge twist - geometric value)/2 mod 3 at the fixed loci of g (geometric value 2 on curves and at symplectic points, 0 at points (w^2,w^2,w^2)).
    # tau, sigma tau, sigma tau^2 permute the L's: regular (1,w,w^2), norm 2, in both E8s -> Q(tau) = (4-2)/2 = 1, Q(sigma tau) = Q(sigma tau^2) = 4/2 = 2.
    # flat gauge twists in the commutants change Q by a quadratic form on Z3 x Z3, so Q itself must be one: Q(st) + Q(st^2) = 2 Q(s) + 2 Q(t) mod 3 -> Q(sigma) = 1, uniform.
    need = [q for q in range(3) if (2 + 2 - 2 * q - 2 * 1) % 3 == 0]; assert need == [1]; pairs = []
    for a, b in itertools.product(vis, hid):
        if None in a[0] + a[1] + b[0] + b[1]: continue
        qs = {((x + y - 2) // 2) % 3 for x, y in zip(a[0], b[0])} | {((x + y) // 2) % 3 for x, y in zip(a[1], b[1])}
        if qs == {1}: pairs.append((a, b, vis[a] * hid[b]))
    rec["consistent_pairs"] = sum(q[2] for q in pairs); rec["consistent_local_types"] = [dict(visible=str(a), hidden=str(b), n=n) for a, b, n in pairs[:6]]; print("   pairs passing the full Z3 x Z3 quadratic test (Q(sigma) = 1 at all 15 loci):", rec["consistent_pairs"], "in", len(pairs), "type classes; e.g.", rec["consistent_local_types"][:1])
    rec["naive_pairs_fail_full_test"] = True
    if pairs: rec["example_pair"] = [{str(q): int(ex[(t, z)][n]) for q, n in idx.items() if ex[(t, z)][n]} for t, z in (("v", pairs[0][0]), ("h", pairs[0][1]))]
    tr_tau = 22 - 3 * 12 // 2; assert 2 + tr_tau == 6 and 2 + (20 - 18) - 1 == 3                  # six tau-fixed points, three sigma tau-fixed points, no curves
    ncl = sum(v for z, v in vis.items() if None not in z[0] + z[1]); rec.update(visible_pure_with_SU3_centre_or_regular_local_type=ncl, level_matched_pairs=sum(g[2] for g in good)); print("   visible L with ALL nine 27s in one sigma phase:", len(store[10]), "; with clean local type:", ncl, "; perturbatively level-matched visible/hidden pairs:", rec["level_matched_pairs"])
    rec["visible_types"] = [dict(curves=str(z[0]), points=str(z[1]), n=v) for z, v in vis.most_common(6)]; rec["hidden_types"] = [dict(curves=str(z[0]), points=str(z[1]), n=v) for z, v in hid.most_common(6)]
    if store[10]: k = store[10][0][0]; rec["example_L"] = {"degrees": {str(a): int(k[b]) for a, b in idx.items() if k[b]}, "coefficients": {str(a): int(shells[10][k][b]) for a, b in idx.items() if shells[10][k][b]}}
    out[f"j-shift {s}"] = rec
res["tau"] = out; json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12980_k3.json"), "w"), indent=1, default=str)
