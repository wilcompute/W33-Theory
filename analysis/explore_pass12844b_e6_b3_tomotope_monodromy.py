r"""Pass 12844b -- (A) E6 radical reduction at p=3: W(E6) on V/R (5-dim over F3) and the quadric Q(4,3) = dual of W(3,3);
(B) affine B3~ (tetrahedral-octahedral honeycomb group, integer Cartan matrix) mod p: order 48 p^3 for odd p = B3 x| D3/pD3,
i.e. the FCC-period tori honeycomb/pD3 (p=3: Monson-Schulte's 27-vertex 3-torus with 54 tetrahedra, 27 octahedra);
(C) monodromy groups and C-connectedness of honeycomb/L for L = 2Z^3 (Q_1), 4Z^3 (Q_2), 2D3, 4D3 and of the tomotope.
"""
import json, os, itertools
import numpy as np
from sympy.combinatorics import Permutation, PermutationGroup
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
def mat_group(gens, p, limit=2_000_000):
    I = np.eye(gens[0].shape[0], dtype=np.int64); key = lambda M: M.tobytes()
    seen = {key(I)}; fr = [I]
    while fr:
        nx = []
        for g in fr:
            for h in gens:
                k = (h @ g) % p
                if key(k) not in seen:
                    seen.add(key(k)); nx.append(k)
                    if len(seen) > limit: return None
        fr = nx
    return len(seen)
def refl_from_cartan(A, p):
    n = len(A); out = []
    for i in range(n):
        M = np.eye(n, dtype=np.int64)
        for j in range(n): M[i, j] = (M[i, j] - A[j][i]) % p   # r_i(alpha_j) = alpha_j - <alpha_j, alpha_i^vee> alpha_i
        out.append(M % p)
    return out
# ---------- (A) E6 at 3
E6 = [[0] * 6 for _ in range(6)]
for i in range(6): E6[i][i] = 2
for a, b in [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5)]: E6[a][b] = E6[b][a] = -1
p = 3
G = np.array(E6) % p
# radical
import sympy as sp
ns = sp.Matrix(E6).applyfunc(lambda x: x % 3)
R = [v for v in sp.Matrix(E6).nullspace()]  # over Q: none; compute mod 3 by brute force
rad = [v for v in itertools.product(range(3), repeat=6) if any(v) and all(sum(E6[i][j] * v[j] for j in range(6)) % 3 == 0 for i in range(6))]
r0 = rad[0]
res["E6_det"] = int(sp.Matrix(E6).det()); res["E6_radical_mod3"] = list(r0)
# V/R: coordinates = drop one coordinate where r0 has 1 (scale)
d = next(i for i in range(6) if r0[i] % 3)
inv = pow(r0[d], -1, 3); rr = np.array([(x * inv) % 3 for x in r0])
keep = [i for i in range(6) if i != d]
def to_q(v):
    v = np.array(v) % 3; v = (v - v[d] * rr) % 3; return tuple(int(x) for x in v[keep])
refl = refl_from_cartan(E6, 3)
def act_q(M):
    B = np.zeros((5, 5), dtype=np.int64)
    for cj, j in enumerate(keep):
        e = np.zeros(6, dtype=np.int64); e[j] = 1
        B[:, cj] = np.array(to_q(M @ e))
    return B % 3
qgens = [act_q(M) for M in refl]
res["W(E6)_image_order_on_V/R"] = mat_group(qgens, 3)
# quadratic form on V/R: Q(x) = x^T G x / 2 with x lifted (radical is isotropic & orthogonal, so well defined)
def lift(q):
    v = np.zeros(6, dtype=np.int64); v[keep] = q; return v
def Qf(q): v = lift(q); return int((v @ np.array(E6) @ v) * 2) % 3   # /2 == *2 mod 3
pts = []
for q in itertools.product(range(3), repeat=5):
    if any(q):
        f = next(x for x in q if x); q2 = tuple((x * pow(f, -1, 3)) % 3 for x in q)
        if q2 not in pts: pts.append(q2)
iso = [q for q in pts if Qf(q) == 0]
nonA = [q for q in pts if Qf(q) == 1]; nonB = [q for q in pts if Qf(q) == 2]
# roots of E6: generate by W orbit of simple roots on V (6-dim), project
roots = set()
fr = [tuple(int(x) for x in np.eye(6, dtype=np.int64)[i]) for i in range(6)]
roots_full = set(fr); 
while fr:
    nx = []
    for r in fr:
        for i in range(6):
            s = list(r); s[i] = r[i] - sum(E6[j][i] * r[j] for j in range(6)); s = tuple(s)
            if s not in roots_full: roots_full.add(s); nx.append(s)
    fr = nx
proj = set()
for r in roots_full:
    q = to_q(r)
    if any(q):
        f = next(x for x in q if x); proj.add(tuple((x * pow(f, -1, 3)) % 3 for x in q))
root_types = {Qf(q) for q in proj}
# totally isotropic lines among isotropic points
B = lambda a, b: int(lift(a) @ np.array(E6) @ lift(b)) % 3
isoset = set(iso); lines = set()
for a, b in itertools.combinations(iso, 2):
    if B(a, b) == 0:
        L = set()
        for s, t in itertools.product(range(3), repeat=2):
            v = tuple((s * x + t * y) % 3 for x, y in zip(a, b))
            if any(v):
                f = next(x for x in v if x); L.add(tuple((x * pow(f, -1, 3)) % 3 for x in v))
        lines.add(frozenset(L))
deg = {q: 0 for q in iso}
for L in lines:
    for q in L: deg[q] += 1
res["E6_at_3"] = dict(projective_points=len(pts), isotropic=len(iso), nonisotropic_types=[len(nonA), len(nonB)],
                      roots=len(roots_full), root_projective_points=len(proj), root_point_type=sorted(root_types),
                      ti_lines=len(lines), points_per_line=sorted({len(L) for L in lines}), lines_per_point=sorted(set(deg.values())))
print("E6", res["W(E6)_image_order_on_V/R"], res["E6_at_3"], flush=True)
# ---------- (B) affine B3~ Cartan, nodes 0-1 (single), 1-2 (single), 1-3 double with 3 short
A = [[2, -1, 0, 0], [-1, 2, -1, -1], [0, -1, 2, 0], [0, -2, 0, 2]]   # A[i][j] = <alpha_j, alpha_i^vee>?  set below
# convention: r_i(alpha_j) = alpha_j - A[j][i] alpha_i with A[j][i] = 2(a_j,a_i)/(a_i,a_i); alpha_3 short: (a1,a3)=-1,(a3,a3)=1,(a1,a1)=2
Cn = [[0] * 4 for _ in range(4)]
ip = {(0, 1): -1, (1, 2): -1, (1, 3): -1}; ln = [2, 2, 2, 1]
for (i, j), v in ip.items():
    Cn[j][i] = 2 * v // ln[i]; Cn[i][j] = 2 * v // ln[j]
for i in range(4): Cn[i][i] = 2
b3 = {}
for p in (2, 3, 5, 7):
    b3[p] = mat_group(refl_from_cartan(Cn, p), p)
    print("B3~ mod", p, b3[p], "48p^3 =", 48 * p ** 3, flush=True)
res["B3affine_mod_p_orders"] = b3
# ---------- (C) honeycomb quotients: Gamma_L = B3~ / L-translations, flags = Gamma_L x {tet, oct}
def rho():
    I = np.eye(3, dtype=int)
    r1 = (I[[0, 2, 1]], np.zeros(3, int)); r2 = (I[[1, 0, 2]], np.zeros(3, int)); r3 = (np.diag([1, 1, -1]), np.zeros(3, int))
    r0 = (np.array([[0, -1, 0], [-1, 0, 0], [0, 0, 1]]), np.array([1, 1, 0]))   # reflection in x+y=1
    return [r0, r1, r2, r3]
def make_reduce(kind, c):
    if kind == "Z":
        def red(t): return tuple(int(x) % c for x in t)
    else:
        Bm = c * np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1]]).T; Binv2 = np.round(2 * np.linalg.inv(Bm) * c).astype(int)  # 2c*Binv integer
        def red(t):
            u = (Binv2 @ np.array(t))            # = 2c * coords
            u = u % (2 * c)
            v = (Bm @ u)
            assert all(x % (2 * c) == 0 for x in v)
            return tuple(int(x // (2 * c)) for x in v)
    return red
def build(kind, c, inversion=False):
    red = make_reduce(kind, c); gens = rho()
    def key(g):
        M, t = g; k1 = (M.tobytes(), red(t))
        if inversion:
            k2 = ((-M).tobytes(), red(-t)); return min(k1, k2)
        return k1
    def mul(a, b): return (a[0] @ b[0], a[0] @ b[1] + a[1])
    I = (np.eye(3, dtype=int), np.zeros(3, int))
    elems = {key(I): I}; fr = [I]
    while fr:
        nx = []
        for g in fr:
            for h in gens:
                k = mul(h, g); kk = key(k)
                if kk not in elems: elems[kk] = k; nx.append(k)
        fr = nx
    keys = list(elems); idx = {k: i for i, k in enumerate(keys)}; n = len(keys)
    left = [[idx[key(mul(h, elems[k]))] for k in keys] for h in gens]   # alpha_j * mu
    # flags: (mu, 0=tet P) -> index mu, (mu, 1=oct Q) -> n + mu
    def perm(j):
        a = [0] * (2 * n)
        for m in range(n):
            if j in (0, 1): a[m] = left[j][m]; a[n + m] = n + left[j][m]
            elif j == 2: a[m] = left[2][m]; a[n + m] = n + left[3][m]
            else: a[m] = n + m; a[n + m] = m
        return Permutation(a)
    return n, [perm(j) for j in range(4)]
def intersect_order(Ggens, Hgens, limit=20000):
    Gp = PermutationGroup(Ggens); Hp = PermutationGroup(Hgens)
    small, big = (Gp, Hp) if Gp.order() <= Hp.order() else (Hp, Gp)
    if small.order() > limit: return None
    return sum(1 for g in small.generate() if big.contains(g))
mono = {}
for name, kind, c, inv in [("tomotope", "Z", 2, True), ("Q1=hc/2Z3", "Z", 2, False), ("hc/2D3 (FCC period)", "D", 2, False),
                           ("Q2=hc/4Z3", "Z", 4, False), ("hc/4D3 (FCC period)", "D", 4, False)]:
    n, rs = build(kind, c, inv)
    M = PermutationGroup(rs); o = M.order()
    entry = dict(group_order=n, flags=2 * n, monodromy_order=int(o))
    try:
        i_ = intersect_order(rs[:3], rs[1:]); s12 = PermutationGroup(rs[1:3]).order()
        entry["|<r0r1r2> cap <r1r2r3>|"] = i_; entry["|<r1r2>|"] = int(s12)
        entry["C_connected_rank4_test"] = (i_ == s12) if i_ is not None else None
    except Exception as e:
        entry["C_test_error"] = str(e)
    mono[name] = entry
    print(name, entry, flush=True)
res["monodromy"] = mono
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12844b_e6_b3_tomotope_monodromy.json"), "w"), indent=1, default=str)
print("done")
