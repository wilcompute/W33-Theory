"""Pass 13180 A: where the three costs come from.
 (1) E6 has one cubic invariant J = det L + det B + det C - Tr LBC on the 27.  Cost of a pair = |J(x,y,.)|^2 = chance that two carriers merge into a third.  On the L block (labels left x right) this is (1-S_L)(1-S_R)/4 exactly.
 (2) carriers of the same family repel: eta * s_F.   (1)+(2) is the law of Pass 13179 with al = c/4, ga = eta + c/4.
 (3) the triple cost is replaced by the family ladder (depth 0,1,2), a price de per step for a single carrier:  E = eta s_F + de <depth>.   Lowest state of N copies: shape = sorted occupation numbers, so everything is an integer scan; exact for entangled copies.
 (4) which forces survive 1, 2, 3 heights, in all of E6 and in SU(3)^3; which particles stay massless."""
import itertools, json
import numpy as np
from fractions import Fraction as Fr
def eps():
    e = np.zeros((3, 3, 3))
    for p in itertools.permutations(range(3)): e[p] = np.linalg.det(np.eye(3)[list(p)])
    return np.rint(e)
E = eps()
def cubic():                                                              # symmetric d: J = d xxx / 6 ; index = 9*block + 3*row + col, blocks L,B,C
    d = np.zeros((27, 27, 27))
    for k in range(3):
        for p in itertools.permutations(range(3)):
            for q in itertools.permutations(range(3)): d[tuple(9 * k + 3 * p[i] + q[i] for i in range(3))] += E[p] * E[q]
    for a, b, c in itertools.product(range(3), repeat=3):
        for s in itertools.permutations((3 * a + b, 9 + 3 * b + c, 18 + 3 * c + a)): d[s] -= 1
    return d
d = cubic()
def algebra():                                                           # all complex 27x27 X with d(Xx,x,x)=0, and compact form X antihermitian
    rows = np.zeros((27 ** 3, 729)); I = np.eye(27)
    T = np.einsum("ajk,bi->ijkab", d, I).reshape(27 ** 3, 729); rows = T + np.einsum("iak,bj->ijkab", d, I).reshape(27 ** 3, 729) + np.einsum("ija,bk->ijkab", d, I).reshape(27 ** 3, 729)
    w, v = np.linalg.eigh(rows.T @ rows); return v[:, w < 1e-8].T.reshape(-1, 27, 27)
def compact(G):
    H = np.concatenate([(G - G.transpose(0, 2, 1)) / 2, 1j * (G + G.transpose(0, 2, 1)) / 2]); F = np.concatenate([H.real.reshape(len(H), -1), H.imag.reshape(len(H), -1)], 1); u, s, vt = np.linalg.svd(F, full_matrices=False); k = s > 1e-8; B = vt[k]; return B[:, :729].reshape(-1, 27, 27) + 1j * B[:, 729:].reshape(-1, 27, 27)
def tri(X):                                                              # part inside SU(3)^3: no mixing of the three blocks
    M = np.zeros((27, 27), bool)
    for k in range(3): M[9 * k:9 * k + 9, 9 * k:9 * k + 9] = 1
    F = (X * ~M).reshape(len(X), -1); R = np.concatenate([F.real, F.imag], 1); w, v = np.linalg.eigh(R @ R.T); return np.einsum("ab,bij->aij", v[:, w < 1e-9].T, X)
def left(X, V):
    if not len(V): return len(X)
    R = np.concatenate([X @ v for v in V], 1); return len(X) - np.linalg.matrix_rank(np.concatenate([R.real, R.imag], 1), 1e-8)
e = np.eye(27); ix = lambda a, b: 3 * a + b
HE = {"left": [e[ix(2, 2)], e[ix(2, 1)], e[ix(2, 0)]], "right": [e[ix(2, 2)], e[ix(1, 2)], e[ix(0, 2)]]}
def massless(k, r, side="left"):                                         # Weyl particles of three copies without mass from J times symmetric family tables (neutral singlets: extra table, heights squared)
    V = HE[side][:k]; M = np.zeros((81, 81))
    for v in V: y = r.normal(size=(3, 3)); M += np.kron(y + y.T, np.einsum("ijk,k->ij", d, v))
    if k: P = np.zeros((27, k)); P[[int(np.argmax(v)) for v in V], range(k)] = 1; S = np.kron(np.eye(3), P); z = r.normal(size=(3 * k, 3 * k)); M += S @ (z + z.T) @ S.T
    return 81 - np.linalg.matrix_rank(M, 1e-8)
def energy(n, eta, de): N = sum(n); s = sorted(n, reverse=True); return eta * Fr(s[0] * (s[0] - 1) + s[1] * (s[1] - 3) + s[2] * (s[2] - 5), N * (N - 1)) + de * Fr(n[1] + 2 * n[2], N)
def scan(N, x): return min(((energy((a, b, N - a - b), Fr(1), x), (a, b, N - a - b)) for a in range(N + 1) for b in range(N + 1 - a)))[1]
if __name__ == "__main__":
    o = {}; r = np.random.default_rng(0)
    K = np.einsum("ija,kla->ijkl", d[:9, :9], d[:9, :9]).reshape(81, 81); P = np.eye(81).reshape(3, 3, 3, 3, 81); SL = P.transpose(2, 1, 0, 3, 4).reshape(81, 81); SR = P.transpose(0, 3, 2, 1, 4).reshape(81, 81); I = np.eye(81); Q = (I - SL) @ (I - SR) / 4; o["pair_cost_equals_projector"] = [float(abs(K - K[K > 0].max() * 0 - c * Q).max()) for c in [np.trace(K) / np.trace(Q)]] + [float(np.trace(K) / np.trace(Q))]
    G = algebra(); X = compact(G); Y = tri(X); o["E6_dim"] = len(X); o["tri_dim"] = len(Y)
    o["forces_left"] = {s: dict(E6=[left(X, HE[s][:k]) for k in range(4)], SU3cubed=[left(Y, HE[s][:k]) for k in range(4)]) for s in HE}; o["massless_matter"] = {s: [int(massless(k, r, s)) for k in range(4)] for s in HE}
    f = 7 / 4; g = [2 * a + f * b for a, b in zip(o["forces_left"]["left"]["SU3cubed"], o["massless_matter"]["left"])]; o["hot_dof"] = g; o["hot_window_gamma_over_p"] = [2 * (g[1] - g[2]), 6 * (g[2] - g[3])]
    o["ladder"] = {}
    for N in (2, 3, 4, 6, 10, 20, 60, 200):
        c = {}
        for z in range(1, 50): x = Fr(z, 20); n = scan(N, x); c.setdefault(sum(k > 0 for k in n), []).append(float(x))
        o["ladder"][N] = {k: [min(v), max(v)] for k, v in c.items()}
    o["ratio_p1_p2"] = {str(float(x)): [scan(600, x), float((2 + x) / (2 - x))] for x in (Fr(7, 10), Fr(1), Fr(3, 2), Fr(19, 10))}
    print(json.dumps(o, default=float)); json.dump(o, open("../data/toe_pass13180_law.json", "w"), indent=1, default=float)
