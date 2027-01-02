"""Pass 13207 G: other hidden spaces.  tetraquadric (h11 = 4), V = sum of five line bundles L_a = O(k_a), free group of order 2 or 4, three families.
 a string on a curve of degrees n >= 0 carries the charge vector  sum_i n_i k^i  (k^i = the i-th entries of the five k_a).  an operator with weight w may be produced if  w + sum n_i k^i  is a multiple of (1,1,1,1,1).
 dangerous (dimension four): ten_a five_bc five_de, all different, all families present.   exact protection: w is not even in the lattice spanned by the k^i and (1,1,1,1,1): then no string of any degree can do it.
 masses: for each Higgs position (ten_a ten_b H_ab ; ten_a five_bc H_de):  which entries are allowed at tree, which by strings of total degree <= 2."""
import sys, json, itertools
import numpy as np
E3 = lambda k: sum(np.prod(k[..., list(c)], axis=-1) for c in itertools.combinations(range(4), 3))
ind = lambda k: 2 * E3(k) + 2 * k.sum(-1)
def slope(K):
    """a point t > 0 of the Kaehler cone with all slopes zero, or None"""
    u, s, v = np.linalg.svd(K.astype(float)); N = v[(s > 1e-9).sum():]
    if not len(N): return None
    r = np.random.default_rng(0); Cn = r.normal(size=(4000, len(N))); S = Cn @ N; S = S[(S > 0).all(1)] if len(N) > 1 else np.array([x for x in (N[0], -N[0]) if (x > 1e-9).all()])
    for x in S[:60]:          # s_i = e2 of the other three t; solve by Newton from equal t
        x = x / x.sum() * 12; t = np.ones(4)
        for _ in range(60):
            e1 = t.sum(); f = np.array([sum(t[j] * t[k] for j, k in itertools.combinations([m for m in range(4) if m != i], 2)) for i in range(4)]) - x; J = np.array([[0 if i == j else e1 - t[i] - t[j] for j in range(4)] for i in range(4)])
            try: t = t - .7 * np.linalg.solve(J, f)
            except np.linalg.LinAlgError: break
        if np.abs(f).max() < 1e-8 and t.min() > 1e-2 * t.max(): return t          # the edge of the cone does not count
def inlat(w, L):
    """is w an integer combination of the rows of L?"""
    from sympy import Matrix, ZZ
    from sympy.matrices.normalforms import smith_normal_form as snf
    d = lambda M: [abs(x) for x in (lambda D: [D[i, i] for i in range(min(D.shape))])(snf(Matrix(M), domain=ZZ)) if x]
    a, b = d(L), d(L + [w]); p = lambda x: int(np.prod([int(y) for y in x])); return len(a) == len(b) and p(a) == p(b)
def reach(w, K, top=2): return any((lambda x: (x == x[0]).all())(w + np.array(n) @ K.T) for n in itertools.product(range(top + 1), repeat=4) if 0 < sum(n) <= top)
def scan(B, G):
    k = np.array(list(itertools.product(range(-B, B + 1), repeat=4))); i = ind(k); mix = ((k > 0).any(1) & (k < 0).any(1)) | (k == 0).all(1); ok = mix & (i <= 0) & (i >= -3 * G) & (i % G == 0); k, i = k[ok], i[ok]; n = len(k); P = ind(k[:, None] + k[None]); good = (P <= 0) & (P >= -3 * G) & (P % G == 0); seen, out = set(), []; pos = {tuple(x): a for a, x in enumerate(k)}
    for a in range(n):
        ca = np.where(good[a])[0]; ca = ca[ca >= a]
        for b in ca:
            if i[a] + i[b] < -3 * G: continue
            cb = ca[(ca >= b) & good[b][ca]]
            for c in cb:
                if i[a] + i[b] + i[c] < -3 * G: continue
                cd = cb[(cb >= c) & good[c][cb]]
                if not len(cd): continue
                e = -(k[a] + k[b] + k[c]) - k[cd]
                for d, x in zip(cd, e):
                    f = pos.get(tuple(x))
                    if f is None or f < d or not (good[a, f] and good[b, f] and good[c, f] and good[d, f]) or i[[a, b, c, d, f]].sum() != -3 * G: continue
                    K = k[[a, b, c, d, f]]; c2 = [-sum(2 * sum(r[p] * r[q] for p, q in itertools.combinations([m for m in range(4) if m != j], 2)) for r in K) for j in range(4)]          # -1/2 d_jpq k^p k^q
                    if max(c2) > 24: continue
                    key = min(tuple(sorted(map(tuple, K[:, list(p)]))) for p in itertools.permutations(range(4)))
                    if key not in seen: seen.add(key); out.append(np.array(key))
    return out
def study(K, G):
    t = slope(K)
    if t is None: return None
    T = [a for a in range(5) if ind(K[a]) < 0]; F = [(a, b) for a, b in itertools.combinations(range(5), 2) if ind(K[a] + K[b]) < 0]; un = lambda *s: np.bincount(np.array(s), minlength=5); L = [list(map(int, K[:, j])) for j in range(4)] + [[1] * 5]
    bad = [(a, x, y) for a in T for x, y in itertools.combinations_with_replacement(F, 2) if True]; tree = [o for o in bad if len({o[0], *o[1], *o[2]}) == 5]; exact = not any(inlat(list(map(int, un(a, *x, *y))), L) for a, x, y in bad) ; near = any(reach(un(a, *x, *y), K) for a, x, y in bad)
    o = dict(k=K.tolist(), G=G, t=(t / t.min()).tolist(), tree_danger=bool(tree), exact=bool(exact), string_danger=bool(near), higgs=[])
    for h in itertools.combinations(range(5), 2):          # Hu in h* , Hd in h: a vector pair
        if ind(K[h[0]] + K[h[1]]) != 0: continue
        H = un(*h); up = [(a, b, un(a, b) - H) for a, b in itertools.combinations_with_replacement(T, 2)]; dn = [(a, x, un(a, *x) + H) for a in T for x in F]; flat = lambda w: bool((w == w[0]).all()); o["higgs"].append(dict(h=h, up_tree=sum(flat(w) for *_, w in up), up_string=sum(not flat(w) and reach(w, K) for *_, w in up), down_tree=sum(flat(w) for *_, w in dn), down_string=sum(not flat(w) and reach(w, K) for *_, w in dn)))
    return o
if __name__ == "__main__":
    B, G = int(sys.argv[1]), int(sys.argv[2]); M = scan(B, G); print("B", B, "group", G, "candidates", len(M), flush=True); R = [x for x in (study(K, G) for K in M) if x]; n = lambda f: sum(bool(f(x)) for x in R)
    print("with a vacuum direction", len(R), "| no danger at tree", n(lambda x: not x["tree_danger"]), "| of these danger from strings of degree <= 2", n(lambda x: not x["tree_danger"] and x["string_danger"]), "| exact protection", n(lambda x: x["exact"]), "| exact and a top mass", n(lambda x: x["exact"] and any(h["up_tree"] for h in x["higgs"])), "| exact, top, and more masses from strings", n(lambda x: x["exact"] and any(h["up_tree"] and h["up_string"] + h["down_string"] for h in x["higgs"])), "| and bottom at tree", n(lambda x: x["exact"] and any(h["up_tree"] and h["down_tree"] for h in x["higgs"])))
    json.dump(R, open("../data/toe_pass13207_even_%d_%d.json" % (B, G), "w"))
