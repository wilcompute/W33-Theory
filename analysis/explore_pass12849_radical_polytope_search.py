r"""Pass 12849 -- systematic radical-reduction search for regular polytopes like the 11-cell and 57-cell.
For every hyperbolic string Coxeter diagram [p,q,r] with entries in {3,4,5,6}: compute the norm of the Cartan determinant
(A_ij = -2cos(pi/m)), and for every prime ell | norm (ell < 60, residue field size <= 400) and every embedding of the
cosine field into F_q (q = ell or ell^2), reduce: if det = 0 the reflections act on V/R; take the projective image
Gamma, test the string C-group property (orders of r_i r_j preserved; Gamma_0 n Gamma_3 = Gamma_03; facet and vertex-figure
intersection properties), and record vertices, cells and whether the facets / vertex figures are hemi (locally projective).
"""
import itertools, json, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
MINPOLY = {3: None, 4: (0, -2), 5: (-1, -1), 6: (0, -3)}   # c_m = -2cos(pi/m)?  we use 2cos: x^2 + a x + b
# 2cos(pi/m): m=3 -> 1, m=4 -> sqrt2 (x^2-2), m=5 -> phi (x^2-x-1), m=6 -> sqrt3 (x^2-3)
SPHERICAL_ORDER = {(3, 3): 24, (3, 4): 48, (4, 3): 48, (3, 5): 120, (5, 3): 120}

class GF:
    """GF(ell^k), k in {1,2}; elements are ints 0..q-1 (a + b t), t^2 = s t + n."""
    def __init__(self, ell, k):
        self.p, self.k, self.q = ell, k, ell ** k
        if k == 2:
            for s, n in itertools.product(range(ell), repeat=2):
                if all((x * x - s * x - n) % ell for x in range(ell)): self.s, self.n = s, n; break
        self.mul_t = {}
    def add(self, x, y):
        p = self.p
        if self.k == 1: return (x + y) % p
        return (x % p + y % p) % p + p * ((x // p + y // p) % p)
    def neg(self, x):
        p = self.p
        if self.k == 1: return (-x) % p
        return (-(x % p)) % p + p * ((-(x // p)) % p)
    def mul(self, x, y):
        p = self.p
        if self.k == 1: return x * y % p
        a, b = x % p, x // p; c, d = y % p, y // p
        # (a+bt)(c+dt) = ac + (ad+bc) t + bd t^2,  t^2 = s t + n
        r0 = (a * c + b * d * self.n) % p; r1 = (a * d + b * c + b * d * self.s) % p
        return r0 + p * r1
    def inv(self, x):
        return self.pow(x, self.q - 2)
    def pow(self, x, e):
        r = 1
        while e:
            if e & 1: r = self.mul(r, x)
            x = self.mul(x, x); e >>= 1
        return r
    def const(self, c): return c % self.p

def two_cos_roots(F, m):
    """all elements x of F with minpoly of 2cos(pi/m) vanishing (Galois choices)."""
    if m == 2: return [0]
    if m == 3: return [1]
    a, b = {4: (0, -2), 5: (-1, -1), 6: (0, -3)}[m]
    return [x for x in range(F.q) if F.add(F.add(F.mul(x, x), F.mul(F.const(a), x)), F.const(b)) == 0]

def cartan_num(ms):
    n = len(ms) + 1; A = 2 * np.eye(n)
    for i, m in enumerate(ms): A[i, i + 1] = A[i + 1, i] = -2 * math.cos(math.pi / m)
    return A

def norm_det(ms):
    # product of det over all Galois embeddings: 2cos(pi/m) -> 2cos(k pi/m), k odd coprime to 2m... use k in (Z/2L)^*
    L = 1
    for m in ms: L = L * m // math.gcd(L, m)
    vals = set()
    for a in range(1, 2 * L):
        if math.gcd(a, 2 * L) != 1: continue
        n = len(ms) + 1; A = 2 * np.eye(n)
        for i, m in enumerate(ms): A[i, i + 1] = A[i + 1, i] = -2 * math.cos(a * math.pi / m)
        vals.add(round(np.linalg.det(A), 9))
    N = 1.0
    for v in vals: N *= v
    return int(round(N)), sorted(vals)

def factor(n):
    n = abs(n); out = []; d = 2
    while d * d <= n:
        while n % d == 0: out.append(d); n //= d
        d += 1
    if n > 1: out.append(n)
    return sorted(set(out))

def nullspace(F, A):
    n = len(A); M = [row[:] for row in A]; piv = []; r = 0
    for c in range(n):
        pr = next((i for i in range(r, n) if M[i][c]), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]; iv = F.inv(M[r][c]); M[r] = [F.mul(x, iv) for x in M[r]]
        for i in range(n):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [F.add(a, F.neg(F.mul(f, b))) for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    out = []
    for fc in [c for c in range(n) if c not in piv]:
        v = [0] * n; v[fc] = 1
        for i, c in enumerate(piv): v[c] = F.neg(M[i][fc])
        out.append(v)
    return out

def analyse(ms, F, cs):
    n = len(ms) + 1
    A = [[0] * n for _ in range(n)]
    for i in range(n): A[i][i] = 2 % F.p
    for i, (m, c) in enumerate(zip(ms, cs)): A[i][i + 1] = A[i + 1][i] = F.neg(c)
    R = nullspace(F, A)
    if not R: return None
    # reflections on V (column vectors): s_i(v) = v - (A v)_i e_i
    refl = []
    for i in range(n):
        M = [[1 if r == c else 0 for c in range(n)] for r in range(n)]
        for c in range(n): M[i][c] = F.add(M[i][c], F.neg(A[i][c]))
        refl.append(M)
    # quotient V/R: drop the free coordinate of each null vector (nullspace vectors have 1 there, 0 at other free coords)
    drop = [next(j for j in range(n) if v[j] == 1 and all(w[j] == 0 for w in R if w is not v)) for v in R]
    keep = [j for j in range(n) if j not in drop]
    d = len(keep)
    if d < 2: return dict(radical_dim=len(R), quotient_dim=d, order=1, string_C_group=False)
    def reduce(v):
        v = v[:]
        for w, j in zip(R, drop):
            if v[j]: f = v[j]; v = [F.add(a, F.neg(F.mul(f, b))) for a, b in zip(v, w)]
        return [v[j] for j in keep]
    def lift(u):
        v = [0] * n
        for j, x in zip(keep, u): v[j] = x
        return v
    def apply(M, v): return [ (lambda row: sum_(row, v))(M[r]) for r in range(n)]
    def sum_(row, v):
        s = 0
        for a, b in zip(row, v): s = F.add(s, F.mul(a, b))
        return s
    Q = []
    for M in refl:
        cols = [reduce(apply(M, lift([1 if k == j else 0 for k in range(d)]))) for j in range(d)]
        Q.append(tuple(tuple(cols[c][r] for c in range(d)) for r in range(d)))
    def norm(M):
        flat = [x for row in M for x in row]; f = next(x for x in flat if x); iv = F.inv(f)
        return tuple(tuple(F.mul(x, iv) for x in row) for row in M)
    def mm(X, Y):
        return tuple(tuple(sum_(X[r], [Y[k][c] for k in range(d)]) for c in range(d)) for r in range(d))
    Q = [norm(M) for M in Q]
    def closure(gs, cap=60000):
        I = norm(tuple(tuple(1 if r == c else 0 for c in range(d)) for r in range(d)))
        S = {I}; fr = [I]
        while fr:
            nx = []
            for X in fr:
                for g in gs:
                    Y = norm(mm(X, g))
                    if Y not in S:
                        S.add(Y); nx.append(Y)
                        if len(S) > cap: return None
            fr = nx
        return S
    G = closure(Q)
    if G is None: return dict(radical_dim=len(R), quotient_dim=d, order='>cap')
    def order_of(X):
        I = norm(tuple(tuple(1 if r == c else 0 for c in range(d)) for r in range(d))); k = 1; Y = X
        while Y != I: Y = norm(mm(Y, X)); k += 1
        return k
    rec = dict(radical_dim=len(R), quotient_dim=d, order=len(G))
    gens_distinct = len(set(Q)) == n
    full_m = ms + [2] * 0
    orders_ok = all(order_of(norm(mm(Q[i], Q[i + 1]))) == ms[i] for i in range(n - 1)) and \
        all(order_of(norm(mm(Q[i], Q[j]))) == 2 for i in range(n) for j in range(i + 2, n)) and all(Q[i] != norm(tuple(tuple(1 if r == c else 0 for c in range(d)) for r in range(d))) for i in range(n))
    sub = lambda idx: closure([Q[i] for i in idx])
    G0 = sub(range(1, n)); G3 = sub(range(0, n - 1)); G03 = sub(range(1, n - 1))
    ok = gens_distinct and orders_ok and G0 is not None and G3 is not None and (G0 & G3) == G03
    if ok and n == 4:
        ok = ok and (sub([0, 1]) & sub([1, 2])) == sub([1]) and (sub([1, 2]) & sub([2, 3])) == sub([2])
    rec.update(string_C_group=bool(ok), orders_preserved=bool(orders_ok))
    if ok:
        rec.update(vertices=len(G) // len(G0), cells=len(G) // len(G3), facet_group=len(G3), vertex_figure_group=len(G0))
        fk, vk = tuple(ms[:2]), tuple(ms[1:])
        rec['facet_hemi'] = SPHERICAL_ORDER.get(fk) == 2 * len(G3)
        rec['vertex_figure_hemi'] = SPHERICAL_ORDER.get(vk) == 2 * len(G0)
        rec['facet_full_spherical'] = SPHERICAL_ORDER.get(fk) == len(G3)
    return rec

results = []
for ms in itertools.product([3, 4, 5, 6], repeat=3):
    ms = list(ms)
    if ms[::-1] < ms: continue                 # dual pairs counted once
    det = np.linalg.det(cartan_num(ms))
    if det > 1e-9 or abs(det) < 1e-9: continue  # spherical or affine
    N, vals = norm_det(ms)
    entry = dict(diagram=ms, det=round(det, 6), norm=N, primes=factor(N), reductions=[])
    for ell in factor(N):
        if ell >= 60: continue
        for k in (1, 2):
            if ell ** k > 400: continue
            F = GF(ell, k)
            roots = [two_cos_roots(F, m) for m in ms]
            if any(not r for r in roots): continue
            if k == 2 and all(all(x < ell for x in r) for r in roots):
                continue                         # everything already defined over F_ell
            for cs in itertools.product(*roots):
                rec = analyse(ms, F, list(cs))
                if rec is None: continue
                rec.update(ell=ell, q=F.q, cosines=list(cs))
                entry['reductions'].append(rec)
    results.append(entry)
    print(ms, 'norm', N, [(r['q'], r.get('order'), r.get('string_C_group'), r.get('vertices'), r.get('facet_hemi'), r.get('vertex_figure_hemi')) for r in entry['reductions']], flush=True)
polys = []
for e in results:
    for r in e['reductions']:
        if r.get('string_C_group'):
            polys.append(dict(diagram=e['diagram'], q=r['q'], order=r['order'], vertices=r['vertices'], cells=r['cells'],
                              facet_hemi=r['facet_hemi'], vertex_figure_hemi=r['vertex_figure_hemi']))
uniq = {}
for p in polys: uniq.setdefault((tuple(p['diagram']), p['q'], p['order'], p['vertices'], p['cells']), p)
out = dict(diagrams=results, string_C_groups=list(uniq.values()))
json.dump(out, open(os.path.join(ROOT, 'data', 'explore_pass12849_radical_polytope_search.json'), 'w'), indent=1, default=str)
print('string C-groups found:')
for p in uniq.values(): print(p)
