r"""Pass 12857c -- is the symmetric trinification vacuum an SO(10) vacuum?  Build e6 (complex) as the Lie algebra of 27x27
matrices M with dN(z)[Mz] = 0 identically (N = det A + det B + det C - Tr ABC), its compact form k = e6 & u(27), and compute
for several vacua v: dim_C stab(v) in e6_C, dim_R stab(v) in k, the rank of the compact stabiliser (dimension of the
centraliser of a generic element), and dim of stab & su(3)_colour (factor 1).  Rank-one orbit: compact stabiliser Spin(10)
(dim 45, rank 5); rank three with N = 1 and |z#| maximal: F4 (dim 52, rank 4)."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rng = np.random.default_rng(12857)
def blocks(z): return z[:9].reshape(3, 3), z[9:18].reshape(3, 3), z[18:].reshape(3, 3)
def adj(X):
    M = np.zeros((3, 3), complex)
    for i in range(3):
        for j in range(3):
            M[j, i] = (-1) ** (i + j) * np.linalg.det(np.delete(np.delete(X, i, 0), j, 1))
    return M
def gradN(z):
    A, B, C = blocks(z)
    return np.concatenate([(adj(A).T - (B @ C).T).ravel(), (adj(B).T - (C @ A).T).ravel(), (adj(C).T - (A @ B).T).ravel()])
# linear conditions: for random z, sum_i gradN(z)_i (M z)_i = 0  ->  sum_{ij} g_i z_j M_ij = 0
rows = []
for _ in range(1200):
    z = rng.normal(size=27) + 1j * rng.normal(size=27)
    rows.append(np.outer(gradN(z), z).ravel())
R = np.array(rows)
u, s, vh = np.linalg.svd(R)
null = vh[(s > 1e-8 * s[0]).sum():].conj()
res = {'dim_e6_complex': int(len(null))}
basisC = [n.reshape(27, 27) for n in null]
# compact form: anti-hermitian elements of the complex span -> real linear algebra
# M = sum c_k B_k (c complex); condition M + M^dag = 0
Breal = []
for Bk in basisC:
    Breal.append(Bk); Breal.append(1j * Bk)
cols = np.array([np.concatenate([(X + X.conj().T).real.ravel(), (X + X.conj().T).imag.ravel()]) for X in Breal]).T
u, s, vh = np.linalg.svd(cols)
nk = vh[(s > 1e-8 * s[0]).sum():]
K = [sum(c * X for c, X in zip(v, Breal)) for v in nk]
res['dim_compact_form'] = len(K)
Kv = np.array([X.ravel() for X in K])
def compact_stab(vs):
    cols = np.array([np.concatenate([np.concatenate([(X @ v).real, (X @ v).imag]) for v in vs]) for X in K]).T
    u, s, vh = np.linalg.svd(cols)
    ns = vh[(s > 1e-9 * max(1, s[0])).sum():]
    return [sum(c * X for c, X in zip(v, K)) for v in ns]
def complex_stab_dim(v):
    cols = np.array([X @ v for X in basisC]).T
    return int(len(basisC) - np.linalg.matrix_rank(cols, tol=1e-9))
def rank_of(S):
    if not S: return 0
    Y = sum(rng.normal() * X for X in S)
    cols = np.array([(Y @ X - X @ Y).ravel() for X in S]).T
    cols = np.vstack([cols.real, cols.imag])
    return int(len(S) - np.linalg.matrix_rank(cols, tol=1e-8))
# colour su(3) on factor 1: A -> g A (rows), C -> C g^-1 (columns); generators in 27x27
lam = np.zeros((8, 3, 3), complex)
lam[0][0, 1] = lam[0][1, 0] = 1; lam[1][0, 1] = -1j; lam[1][1, 0] = 1j; lam[2][0, 0] = 1; lam[2][1, 1] = -1
lam[3][0, 2] = lam[3][2, 0] = 1; lam[4][0, 2] = -1j; lam[4][2, 0] = 1j; lam[5][1, 2] = lam[5][2, 1] = 1
lam[6][1, 2] = -1j; lam[6][2, 1] = 1j; lam[7] = np.diag([1, 1, -2]) / np.sqrt(3)
I3 = np.eye(3)
def colour_gen(Y):
    M = np.zeros((27, 27), complex)
    M[:9, :9] = np.kron(Y, I3)                 # A_ij -> sum_k Y_ik A_kj
    M[18:, 18:] = -np.kron(I3, Y.T)            # C_ki -> -sum_l C_kl Y_li
    return M
col = [colour_gen(1j * l / 2) for l in lam]
res['colour_in_e6'] = bool(np.linalg.matrix_rank(np.array([X.ravel() for X in K + col]), tol=1e-8) == len(K))
def colour_dim(S):
    if not S: return 0
    a = np.array([X.ravel() for X in S]); b = np.array([X.ravel() for X in col])
    return int(len(S) + 8 - np.linalg.matrix_rank(np.vstack([a, b]), tol=1e-8))
def vec(A=None, B=None, C=None):
    Z = np.zeros((3, 3), complex)
    return np.concatenate([(A if A is not None else Z).ravel(), (B if B is not None else Z).ravel(), (C if C is not None else Z).ravel()])
E = lambda i, j: np.eye(3)[:, [i]] @ np.eye(3)[[j], :]
vacua = {'symmetric A=B=C=1': vec(I3, I3, I3), 'A = E11 (rank-one entry, coloured)': vec(A=E(0, 0)),
         'B = E33 (colourless rank-one entry, SO(10)-type)': vec(B=E(2, 2)), 'A = 1 (rank 3)': vec(A=I3.astype(complex)),
         'B = 1 (colourless rank 3)': vec(B=I3.astype(complex)), 'B = diag(1,1,0) (rank 2)': vec(B=np.diag([1, 1, 0]).astype(complex))}
out = {}
for name, v in vacua.items():
    S = compact_stab([v])
    out[name] = {'dim_C_stab': complex_stab_dim(v), 'dim_compact_stab': len(S), 'rank_compact_stab': rank_of(S),
                 'dim_stab_and_colour': colour_dim(S)}
res['vacua'] = out
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12857c_rank_one_so10.json'), 'w'), indent=1)
