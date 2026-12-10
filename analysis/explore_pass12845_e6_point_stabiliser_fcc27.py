r"""Pass 12845a -- (1) Is the affine-B3-mod-3 group (27-vertex FCC 3-torus T/3D3, Z3^3 x| B3, order 1296) the stabiliser in
W(E6) = SO(5,3) of an isotropic point of Q(4,3) (= a line of W(3,3))?  Check: order, normal elementary abelian 3^3 acting
regularly on the 27 isotropic points not perpendicular to it, quotient of order 48 with B3 element-order statistics, subdegrees
1+6+12+8, and the 12-orbital graph vs the FCC torus graph D3/3D3 (spectra).
(2) Radical-reduction relatives: E7 (det 2) at p=2 -> image order (expect |Sp(6,2)| = 1451520 = |W(E7)|/2); E8 det 1 (none).
"""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
def cartan(n, edges):
    A = [[0] * n for _ in range(n)]
    for i in range(n): A[i][i] = 2
    for a, b in edges: A[a][b] = A[b][a] = -1
    return A
def refl(A, p):
    n = len(A); out = []
    for i in range(n):
        M = np.eye(n, dtype=np.int64)
        for j in range(n): M[i, j] = (M[i, j] - A[j][i]) % p
        out.append(M % p)
    return out
def radical_quotient(A, p):
    n = len(A)
    rad = [v for v in itertools.product(range(p), repeat=n) if any(v) and all(sum(A[i][j] * v[j] for j in range(n)) % p == 0 for i in range(n))]
    r0 = np.array(rad[0]); d = next(i for i in range(n) if r0[i] % p)
    rr = (r0 * pow(int(r0[d]), -1, p)) % p; keep = [i for i in range(n) if i != d]
    def to_q(v):
        v = np.array(v) % p; v = (v - v[d] * rr) % p; return v[keep]
    def act(M):
        B = np.zeros((n - 1, n - 1), dtype=np.int64)
        for cj, j in enumerate(keep):
            e = np.zeros(n, dtype=np.int64); e[j] = 1; B[:, cj] = to_q(M @ e)
        return B % p
    return act, keep, len(rad)
def closure(gens, p, store=True, limit=3_000_000):
    I = np.eye(gens[0].shape[0], dtype=np.int64); seen = {I.tobytes(): I}; fr = [I]
    while fr:
        nx = []
        for g in fr:
            for h in gens:
                k = (h @ g) % p; kb = k.tobytes()
                if kb not in seen:
                    seen[kb] = k if store else None; nx.append(k)
                    if len(seen) > limit: return None
        fr = nx
    return seen
# ---------- E6 at 3
E6 = cartan(6, [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5)])
act, keep, nrad = radical_quotient(E6, 3)
gens = [act(M) for M in refl(E6, 3)]
W = closure(gens, 3); res["W_E6_order"] = len(W)
Gq = np.array(E6)[np.ix_(keep, keep)] % 3          # bilinear form on V/R in kept coordinates (radical is orthogonal to all)
def norm(v):
    v = np.array(v) % 3; f = next(x for x in v if x); return tuple(int(x) for x in (v * pow(int(f), -1, 3)) % 3)
pts = sorted({norm(v) for v in itertools.product(range(3), repeat=5) if any(v)})
Q = lambda v: int(np.array(v) @ Gq @ np.array(v)) % 3
iso = [v for v in pts if Q(v) == 0]; assert len(iso) == 40
B = lambda a, b: int(np.array(a) @ Gq @ np.array(b)) % 3
x0 = iso[0]
stab = [M for M in W.values() if norm(M @ np.array(x0)) == x0]
res["isotropic_point_stabiliser_order"] = len(stab)
opp = [v for v in iso if B(v, x0) != 0]; res["opposite_points"] = len(opp)
oidx = {v: i for i, v in enumerate(opp)}
def perm(M): return tuple(oidx[norm(M @ np.array(v))] for v in opp)
perms = [perm(M) for M in stab]
def order(pm):
    k, cur = 1, pm
    while cur != tuple(range(len(pm))):
        cur = tuple(pm[i] for i in cur); k += 1
    return k
ords = {}
for pm in perms: o = order(pm); ords[o] = ords.get(o, 0) + 1
res["stabiliser_element_orders_on_27"] = dict(sorted(ords.items()))
faithful = len(set(perms)) == len(perms); res["faithful_on_27"] = faithful
# normal 3-subgroup acting regularly: elements of order 3 (or 1) acting fixed-point-freely together with identity
fpf3 = [pm for pm in perms if order(pm) == 3 and all(pm[i] != i for i in range(27))]
T = {tuple(range(27))} | set(fpf3)
closed = all(tuple(a[b[i]] for i in range(27)) in T for a in T for b in T)
res["translation_subgroup"] = dict(size=len(T), closed=closed, abelian=all(tuple(a[b[i]] for i in range(27)) == tuple(b[a[i]] for i in range(27)) for a in T for b in T),
                                   regular=sorted({sum(1 for t in T if t[0] == j) for j in range(27)}) == [1])
# point stabiliser inside the stabiliser (fixing opp[0]) : order 48 ; element orders
H = [pm for pm in perms if pm[0] == 0]
ho = {}
for pm in H: o = order(pm); ho[o] = ho.get(o, 0) + 1
res["vertex_stabiliser_on_27"] = dict(order=len(H), element_orders=dict(sorted(ho.items())))
# B3 (signed permutations of 3 coordinates) element orders for comparison
b3 = {}
for perm3 in itertools.permutations(range(3)):
    for sg in itertools.product((1, -1), repeat=3):
        M = np.zeros((3, 3), int)
        for i in range(3): M[i, perm3[i]] = sg[i]
        k, C = 1, M.copy()
        while not np.array_equal(C, np.eye(3, dtype=int)): C = C @ M; k += 1
        b3[k] = b3.get(k, 0) + 1
res["B3_element_orders"] = dict(sorted(b3.items()))
# subdegrees of H on the 27
seen = set(); sub = []
for j in range(27):
    if j in seen: continue
    orb = {pm[j] for pm in H}; seen |= orb; sub.append(sorted(orb))
res["subdegrees"] = sorted(len(o) for o in sub)
# orbital graph for the size-12 suborbit vs FCC torus D3/3D3
o12 = next(o for o in sub if len(o) == 12)
Adj = np.zeros((27, 27))
for pm in perms:
    a = pm[0]
    for j in o12: Adj[pm[0], pm[j]] = 1
Adj = np.maximum(Adj, Adj.T)
ev_w = np.round(np.sort(np.linalg.eigvalsh(Adj)), 6)
D3 = [v for v in itertools.product(range(3), repeat=3)]            # D3/3D3 = Z3^3 in basis (1,1,0),(1,0,1),(0,1,1)
Bm = np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1]]).T; Binv = np.linalg.inv(Bm)
nbrs = [np.array(s) * np.array(v) for v in [(1, 1, 0), (1, 0, 1), (0, 1, 1)] for s in [(1, 1, 1), (1, -1, 1), (-1, 1, 1), (-1, -1, 1)]]
nbrs = [n for n in [np.array([a, b, 0]) for a in (1, -1) for b in (1, -1)] + [np.array([a, 0, b]) for a in (1, -1) for b in (1, -1)] + [np.array([0, a, b]) for a in (1, -1) for b in (1, -1)]]
def coords(v): return tuple(int(round(x)) % 3 for x in Binv @ v)
F = np.zeros((27, 27)); idx = {v: i for i, v in enumerate(D3)}
for v in D3:
    for n in nbrs:
        w = tuple((a + b) % 3 for a, b in zip(v, coords(n))); F[idx[v], idx[w]] = 1
ev_f = np.round(np.sort(np.linalg.eigvalsh(F)), 6)
res["orbital12_spectrum"] = [float(x) for x in ev_w]; res["fcc_torus_spectrum"] = [float(x) for x in ev_f]
res["spectra_equal"] = bool(np.allclose(ev_w, ev_f))
print(json.dumps({k: v for k, v in res.items() if "spectrum" not in k}, indent=1), flush=True)
# ---------- E7 at 2
E7 = cartan(7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (2, 6)])
act7, keep7, nr7 = radical_quotient(E7, 2)
g7 = [act7(M) for M in refl(E7, 2)]
W7 = closure(g7, 2, store=False)
res["E7_at_2"] = dict(det=int(round(np.linalg.det(np.array(E7)))), radical=nr7, image_order=None if W7 is None else len(W7), Sp62=1451520)
print("E7", res["E7_at_2"], flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12845_e6_point_stabiliser_fcc27.json"), "w"), indent=1)
print("done")
# ---------- strict checks: graph isomorphism (orbital-12 graph vs FCC torus) and element orders of affine B3 mod 3
import networkx as nx
Gw = nx.from_numpy_array(Adj); Gf = nx.from_numpy_array(F)
res["graph_isomorphic"] = nx.is_isomorphic(Gw, Gf)
Cn = [[2, -1, 0, 0], [-1, 2, -1, -1], [0, -1, 2, 0], [0, -2, 0, 2]]
Cn = [[0] * 4 for _ in range(4)]
ip = {(0, 1): -1, (1, 2): -1, (1, 3): -1}; ln = [2, 2, 2, 1]
for (i, j), v in ip.items(): Cn[j][i] = 2 * v // ln[i]; Cn[i][j] = 2 * v // ln[j]
for i in range(4): Cn[i][i] = 2
Wb = closure(refl(Cn, 3), 3)
def morder(M, p):
    k, C = 1, M.copy(); I = np.eye(M.shape[0], dtype=np.int64)
    while not np.array_equal(C, I): C = (C @ M) % p; k += 1
    return k
bo = {}
for M in Wb.values(): o = morder(M, 3); bo[o] = bo.get(o, 0) + 1
res["affine_B3_mod3_order"] = len(Wb); res["affine_B3_mod3_element_orders"] = dict(sorted(bo.items()))
res["element_orders_match_stabiliser"] = dict(sorted(bo.items())) == res["stabiliser_element_orders_on_27"]
print("strict", res["graph_isomorphic"], res["affine_B3_mod3_order"], res["affine_B3_mod3_element_orders"], res["element_orders_match_stabiliser"], flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12845_e6_point_stabiliser_fcc27.json"), "w"), indent=1)
