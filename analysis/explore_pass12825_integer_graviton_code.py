r"""Pass 12825b -- integer-stencil graviton constraint code: exact for every Z_N clock link (spin S = (N-1)/2) and U(1).
Forward differences a_i = T_i - 1 in the gauge map, backward b_i = 1 - T_i^{-1}:
   X (gauge):        (G xi)_ij = a_i xi_j + a_j xi_i
   Z (Hamiltonian):  C(h) = sum_ij b_i b_j h_ij - sum_j T_j^{-1} Lap h_jj ,  Lap = sum_k a_k b_k   (all integer)
Fourier: sum_i c_ij a_i = b_j Lap - (b_j/a_j) a_j Lap = 0, so C G = 0 over Z exactly (no 1/2, no doublers).
Checks: C G = 0 over Z; logical count k = 6L^3 - rank_N G - rank_N C for primes N coprime to L; and whether all local
linearised Riemann operators (integer stencils) span the full Z-logical space modulo stabilisers.
"""
import itertools, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); import sys; sys.path.insert(0, HERE)
comps = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
cidx = {c: a for a, c in enumerate(comps)}
def rank_mod(M, p):
    M = M.copy() % p; r = 0; rows, cols = M.shape
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i, c]), None)
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]; M[r] = (M[r] * pow(int(M[r, c]), p - 2, p)) % p
        for i in np.nonzero(M[:, c])[0]:
            if i != r: M[i] = (M[i] - M[i, c] * M[r]) % p
        r += 1
        if r == rows: break
    return r
def build(L):
    n = L ** 3
    site = lambda x: (x[0] % L) * L * L + (x[1] % L) * L + (x[2] % L)
    E = np.eye(3, dtype=int)
    # operators as dict site-offset -> coeff, applied as (O f)(x) = sum coeff * f(x + offset)
    def a(i): return {tuple(E[i]): 1, (0, 0, 0): -1}
    def b(i): return {(0, 0, 0): 1, tuple(-E[i]): -1}
    def Tinv(i): return {tuple(-E[i]): 1}
    def mul(A, B):
        out = {}
        for oa, ca in A.items():
            for ob, cb in B.items():
                o = tuple(np.add(oa, ob)); out[o] = out.get(o, 0) + ca * cb
        return out
    def add(A, B, s=1):
        out = dict(A)
        for o, c in B.items(): out[o] = out.get(o, 0) + s * c
        return out
    Lap = {}
    for k in range(3): Lap = add(Lap, mul(a(k), b(k)))
    G = np.zeros((6 * n, 3 * n), dtype=np.int64); C = np.zeros((n, 6 * n), dtype=np.int64)
    for x in itertools.product(range(L), repeat=3):
        s = site(x)
        for (i, j) in comps:
            row = 6 * s + cidx[(i, j)]
            for o, cf in a(i).items(): G[row, 3 * site(np.add(x, o)) + j] += cf
            for o, cf in a(j).items(): G[row, 3 * site(np.add(x, o)) + i] += cf
        for i in range(3):
            for j in range(3):
                for o, cf in mul(b(i), b(j)).items():
                    C[s, 6 * site(np.add(x, o)) + cidx[tuple(sorted((i, j)))]] += cf
        for j in range(3):
            for o, cf in mul(Tinv(j), Lap).items():
                C[s, 6 * site(np.add(x, o)) + cidx[(j, j)]] -= cf
    # all linearised Riemann components with FORWARD differences (they commute with the gauge map):
    # R_ijkl = a_j a_k h_il + a_i a_l h_jk - a_i a_k h_jl - a_j a_l h_ik   (Z-type, gauge invariant over Z)
    Rrows = []
    quads = [(0, 1, 0, 1), (0, 2, 0, 2), (1, 2, 1, 2), (0, 1, 0, 2), (0, 1, 1, 2), (0, 2, 1, 2)]
    for x in itertools.product(range(L), repeat=3):
        for (i, j, k, l) in quads:
            row = np.zeros(6 * n, dtype=np.int64)
            for (p_, q_, r_, s_, sg) in ((j, k, i, l, 1), (i, l, j, k, 1), (i, k, j, l, -1), (j, l, i, k, -1)):
                for o, cf in mul(a(p_), a(q_)).items():
                    row[6 * site(np.add(x, o)) + cidx[tuple(sorted((r_, s_)))]] += sg * cf
            Rrows.append(row)
    return G, C, np.array(Rrows)
res = {}
for L in (4, 5):
    G, C, R = build(L)
    res[f"L={L}"] = dict(CG_zero_over_Z=bool(np.count_nonzero(C @ G) == 0), RG_zero_over_Z=bool(np.count_nonzero(R @ G) == 0))
    n = L ** 3
    for N in (3, 5, 7, 11):
        if L % N == 0: continue
        rG, rC = rank_mod(G.T, N), rank_mod(C, N)
        k = 6 * n - rG - rC
        rCR = rank_mod(np.vstack([C, R]), N)
        res[f"L={L}"][f"N={N}"] = dict(logical=k, two_L3_plus_4=2 * n + 4, Z_logicals_from_local_Riemann=rCR - rC)
    print(L, res[f"L={L}"], flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12825_integer_graviton_code.json"), "w"), indent=1)
