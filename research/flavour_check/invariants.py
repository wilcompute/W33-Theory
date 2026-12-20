"""Third, convention-free calculation of the loop coefficients.  Spin(10) built on a Fock space of 5 oscillators; the Yukawa tensors 16 x 16 x 10 and 16 x 16bar x 45 are found as the unique null vectors of the Casimir,
 so no charge-conjugation matrix or Clebsch table enters.  Checks: uniqueness; with the whole 16 of scalars light, the coefficients must be the same for quarks and leptons."""
import json, math, itertools
import numpy as np
def setup():
    n = 32; b = []
    for i in range(5):
        m = np.zeros((n, n))
        for s in range(n):
            if s >> i & 1: m[s ^ (1 << i), s] = (-1) ** bin(s & ((1 << i) - 1)).count("1")
        b.append(m)
    g = [x for m in b for x in (m + m.T, (m - m.T) * 1j)]; even = [s for s in range(n) if bin(s).count("1") % 2 == 0]; pairs = list(itertools.combinations(range(10), 2)); S16 = [(-0.25j * (g[i] @ g[j] - g[j] @ g[i]))[np.ix_(even, even)] for i, j in pairs]
    V = []
    for i, j in pairs: m = np.zeros((10, 10), complex); m[i, j], m[j, i] = -1j, 1j; V.append(m)
    # fix relative normalisation/sign by the commutator algebra
    f = lambda T, a, b_: T[a] @ T[b_] - T[b_] @ T[a]
    for a, b_ in ((0, 9), (1, 12), (9, 17)):
        X, W = f(S16, a, b_), f(V, a, b_); c = np.array([np.trace(X @ t) / np.trace(t @ t) for t in S16]); d = np.array([np.trace(W @ t) / np.trace(t @ t) for t in V]); sign = 1 if np.allclose(c, d) else -1
        if not np.allclose(c, d): V = [-v for v in V]; W = f(V, a, b_); d = np.array([np.trace(W @ t) / np.trace(t @ t) for t in V]); assert np.allclose(c, d)
    N = [(i, j) for i, j in pairs]; w = np.array([np.diag(S16[N.index((2 * k, 2 * k + 1))]).real for k in range(5)]).T
    return S16, V, w, pairs
def invariant(S16, V):
    import scipy.sparse as sp, scipy.sparse.linalg as sl
    I16, I10 = sp.identity(16), sp.identity(10); C = sp.csr_matrix((2560, 2560), dtype=complex)
    for s, v in zip(S16, V): a = sp.csr_matrix(np.where(abs(s) > 1e-12, s, 0)); T = sp.kron(sp.kron(a, I16), I10) + sp.kron(sp.kron(I16, a), I10) + sp.kron(sp.kron(I16, I16), sp.csr_matrix(v)); C = C + T @ T
    e, U = sl.eigsh(C.tocsc(), k=3, sigma=-.05); o = np.argsort(e); e, U = e[o], U[:, o]; assert abs(e[0]) < 1e-8 and e[1] > .1; return U[:, 0].reshape(16, 16, 10)
def main(full):
    S16, V, w, pairs = setup(); t = invariant(S16, V); s45 = np.array(S16); X = w[:, :3].sum(1) / 3; TL, TR = (w[:, 3] + w[:, 4]) / 2, (w[:, 3] - w[:, 4]) / 2; lep = np.abs(np.abs(X) - .5) < 1e-9; H = [a for a in range(16) if lep[a] or full]; n = 71
    def Y(x, z):
        out = []
        for f in H:
            M = np.zeros((n, n), complex); M[:16, 16:26] = x * t[:, f, :]; M += M.T; N = np.zeros((n, n), complex); N[:16, 26:] = z * s45[:, f, :].T; N += N.T; out += [(M + N) / 2, 1j * (M - N) / 2]      # psi_a phi_f X ; psi_a phi_f^* X45
        return out
    L = [a for a in range(16) if lep[a] and abs(TL[a]) > 0][0]; q = [a for a in range(16) if not lep[a] and abs(TL[a]) > 0][0]; ten, ff = slice(16, 26), slice(26, 71); P = (Y(1, 0), Y(0, 1), Y(1, 1)); r = {}
    nD = sum(np.vdot(y[q, ten], y[q, ten]).real for k, y in enumerate(P[0]) if abs(TL[H[k // 2]]) > 0 and lep[H[k // 2]])       # normalisation: q H_L D^c summed over H_L components
    nU = sum(np.vdot(y[q, ff], y[q, ff]).real for k, y in enumerate(P[1]) if abs(TL[H[k // 2]]) > 0 and lep[H[k // 2]])
    def co(row, blk, own, other, Ys_own, Ys_oth, no):
        leg = .5 * sum(y.conj().T @ y for y in Ys_oth)[row, row].real; num = den = 0
        for a, y in enumerate(Ys_own):
            u = y[row, blk]; v = 2 * sum(b @ P[2][a].conj().T @ b for b in P[2])[row, blk] - 2 * sum(b @ y.conj().T @ b for b in Ys_own)[row, blk]; num += np.vdot(u, v); den += np.vdot(u, u)
        return float(round(((leg + (num / den).real) / no), 8)), float(round(leg / no, 8)), float(round((num / den).real / no, 8))
    return dict(norm=[nD, nU], down_from_45=co(q, ten, 0, 1, P[0], P[1], nU), lepton_from_45=co(L, ten, 0, 1, P[0], P[1], nU), up_from_10=co(q, ff, 1, 0, P[1], P[0], nD), down_own=float(.5 * sum(y.conj().T @ y for y in P[0])[q, q].real / nD), lepton_own=float(.5 * sum(y.conj().T @ y for y in P[0])[L, L].real / nD))
if __name__ == "__main__":
    a, b = main(False), main(True); print("only H_L, H_R light (total, leg, vertex):", a); print("whole 16 light: quark and lepton must agree:", b["down_from_45"], b["lepton_from_45"]); json.dump(dict(light=a, full=b), open("invariants.json", "w"), indent=1)
