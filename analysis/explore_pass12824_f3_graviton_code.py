r"""Pass 12824b -- linearised-gravity stabiliser code over F_3 (the field of W(3,3)) with BOTH constraints exact.
Qutrits carry the six components h_ij of a symmetric tensor per site of a periodic L^3 lattice (L odd, coprime to 3).
delta_i = 2^{-1}(T_i - T_i^{-1}) mod 3.
 X-type stabilisers (momentum / electric constraint, gauge shifts):  h -> h + G xi,  (G xi)_ij = delta_i xi_j + delta_j xi_i.
 Z-type stabilisers (Hamiltonian constraint):  C(h) = sum_{i,j} (delta_i delta_i h_jj - delta_i delta_j h_ij).
CSS commutation  C . G = 0 (mod 3)  exactly.  Logical qutrits k = 6L^3 - rank_3(G) - rank_3(C); compare with 2 per momentum
(the two graviton polarisations) plus zero-mode extras.
"""
import itertools, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
P = 3; INV2 = 2
comps = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
cidx = {c: a for a, c in enumerate(comps)}
def rank_mod(M, p=P):
    M = M.copy() % p; r = 0; rows, cols = M.shape
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i, c]), None)
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]
        M[r] = (M[r] * pow(int(M[r, c]), p - 2, p)) % p
        nz = np.nonzero(M[:, c])[0]
        for i in nz:
            if i != r: M[i] = (M[i] - M[i, c] * M[r]) % p
        r += 1
        if r == rows: break
    return r
def build(L):
    n = L ** 3
    site = lambda x: (x[0] % L) * L * L + (x[1] % L) * L + (x[2] % L)
    def delta(i, x):            # returns list of (site, coeff) for delta_i acting at x (as a function evaluated at x)
        e = [0, 0, 0]; e[i] = 1
        return [(site([x[k] + e[k] for k in range(3)]), INV2), (site([x[k] - e[k] for k in range(3)]), -INV2)]
    G = np.zeros((6 * n, 3 * n), dtype=np.int64)       # columns: xi_j at site s
    C = np.zeros((n, 6 * n), dtype=np.int64)
    for x in itertools.product(range(L), repeat=3):
        s = site(x)
        # (G xi)_ij(x) = delta_i xi_j (x) + delta_j xi_i (x);  delta_i f(x) = (f(x+e_i)-f(x-e_i))/2
        for (i, j) in comps:
            row = 6 * s + cidx[(i, j)]
            for (t, cf) in delta(i, x): G[row, 3 * t + j] += cf
            for (t, cf) in delta(j, x): G[row, 3 * t + i] += cf
        # C(h)(x) = sum_ij delta_i delta_i h_jj - delta_i delta_j h_ij
        for i in range(3):
            for j in range(3):
                for (t1, c1) in delta(i, x):
                    for (t2, c2) in delta(i, [t1 // (L * L), (t1 // L) % L, t1 % L]):
                        C[s, 6 * t2 + cidx[(j, j)]] += c1 * c2
                    for (t2, c2) in delta(j, [t1 // (L * L), (t1 // L) % L, t1 % L]):
                        a = cidx[tuple(sorted((i, j)))]
                        C[s, 6 * t2 + a] -= c1 * c2
    return G % P, C % P
res = {}
for L in (5, 7):
    G, C = build(L)
    comm = int(np.count_nonzero((C @ G) % P))
    rG, rC = rank_mod(G.T), rank_mod(C)
    n = L ** 3
    k = 6 * n - rG - rC
    res[f"L={L}"] = dict(qutrits=6 * n, rank_gauge_X=rG, rank_hamiltonian_Z=rC, CSS_violations=comm, logical_qutrits=k,
                         two_per_momentum_plus_4=2 * n + 4)
    print(L, res[f"L={L}"], flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12824_f3_graviton_code.json"), "w"), indent=1)

# ---- local gauge-invariant observable: linearised Riemann R_1212(x) = d1d1 h22 + d2d2 h11 - 2 d1d2 h12 (Z-type)
L = 5; n = L ** 3
G, C = build(L)
site = lambda x: (x[0] % L) * L * L + (x[1] % L) * L + (x[2] % L)
def dd(i, j, x):
    out = {}
    ei = [0, 0, 0]; ei[i] = 1; ej = [0, 0, 0]; ej[j] = 1
    for si, ci in ((1, INV2), (-1, -INV2)):
        for sj, cj in ((1, INV2), (-1, -INV2)):
            y = [x[k] + si * ei[k] + sj * ej[k] for k in range(3)]
            out[site(y)] = (out.get(site(y), 0) + ci * cj)
    return out
R = np.zeros(6 * n, dtype=np.int64); x0 = (2, 2, 2)
for t, cf in dd(0, 0, x0).items(): R[6 * t + cidx[(1, 1)]] += cf
for t, cf in dd(1, 1, x0).items(): R[6 * t + cidx[(0, 0)]] += cf
for t, cf in dd(0, 1, x0).items(): R[6 * t + cidx[(0, 1)]] -= 2 * cf
R %= P
commutes = int(np.count_nonzero((R @ G) % P)) == 0
nontrivial = rank_mod(np.vstack([C, R])) > rank_mod(C)
res["Riemann_1212_L5"] = dict(support_qutrits=int(np.count_nonzero(R)), commutes_with_all_X_stabilisers=commutes,
                             nontrivial_logical=bool(nontrivial))
print(res["Riemann_1212_L5"])
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12824_f3_graviton_code.json"), "w"), indent=1)
