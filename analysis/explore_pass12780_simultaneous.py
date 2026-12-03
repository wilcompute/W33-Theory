r"""Pass 12780 (3): full nonperturbative simultaneous matter + hopping model on one link, for the qutrit Shor code (hopping = block phase,
the deconfined orientation): two 9-qutrit blocks, onsite drives on both blocks AND the link hopping drive at once, exact diagonalisation.
Operators: hopping type A (vector c, acting as A^c on block A and A^-c on block B), onsite type B (vectors e_A, e_B), A^c B^e = w^{c.e} B^e A^c.
Basis |e_A, e_B, c> = B^{e_A} B^{e_B} A^{c} A^{-c} |code>|code> with canonical coset representatives (e mod rowspace(S_A), c mod rowspace(S_B)).
  onsite B_i on block A/B: e -> e + d_i reduced e' + t, phase w^{-t.c} (block A) or w^{+t.c} (block B)
  hopping e^{i th_i} A_i^A (A_i^B)^-1: c -> c + d_i reduced, phase w^{e_A,i - e_B,i}
  energy: viol_SB(e_A) + viol_SB(e_B) + 2 viol_SA(c)            (Delta = 1)
Dimension 27 x 27 x 2187 = 1,594,323.  The 27 lowest levels are fitted to the link effective Hamiltonian
  H_eff = E0 - g_m (X_A + X_A^dag + X_B + X_B^dag) - (J e^{i phi} Z_A Z_B^dag + h.c.)    (Z3 gauge-matter link),
giving the simultaneous g_m and |J|.  Compared with separate calculations (onsite-only / hopping-only drives) and with Z3 caging phases
omega^j on block j, which cancel the leading hopping exactly (1 + w + w^2 = 0): the surviving J is purely higher-order and mixed.
usage: py -3 analysis/explore_pass12780_simultaneous.py"""
import json, os, io, contextlib, itertools, time
import numpy as np
from scipy.sparse.linalg import eigsh, LinearOperator, lobpcg
import scipy.sparse as sps
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
w = np.exp(2j * np.pi / 3)
SZs = [];
for b_ in range(3):
    for i in range(2):
        v = np.zeros(9, dtype=np.int64); v[3 * b_ + i] = 1; v[3 * b_ + i + 1] = 2; SZs.append(v)
SA = np.array(SZs) % 3                                                  # detects hopping errors (6 rows)
SB = np.array([[1, 1, 1, 2, 2, 2, 0, 0, 0], [0, 0, 0, 1, 1, 1, 2, 2, 2]]) % 3   # detects onsite errors (2 rows)
n = 9


def rref(M):
    M = M.copy() % 3; piv = []; r = 0
    for col in range(M.shape[1]):
        p = next((i for i in range(r, M.shape[0]) if M[i, col]), None)
        if p is None: continue
        M[[r, p]] = M[[p, r]]; M[r] = (M[r] * M[r, col]) % 3
        for i in range(M.shape[0]):
            if i != r and M[i, col]: M[i] = (M[i] - M[i, col] * M[r]) % 3
        piv.append(col); r += 1
        if r == M.shape[0]: break
    return M[:r], piv


def coset_space(Q):
    """canonical representatives of F3^n / rowspace(Q): free coordinates; reduce(v) -> (index, t) with v = rep + t, t in rowspace(Q)."""
    R, piv = rref(Q); free = [i for i in range(n) if i not in piv]; nf = len(free); dim = 3 ** nf
    reps = np.zeros((dim, n), dtype=np.int64)
    for k in range(dim):
        for j, f in enumerate(free): reps[k, f] = (k // 3 ** (nf - 1 - j)) % 3
    def reduce(V):
        V = V.copy() % 3; T = np.zeros_like(V)
        for p_, col in enumerate(piv):
            coef = V[:, col].copy(); T = (T + np.outer(coef, R[p_])) % 3; V = (V - np.outer(coef, R[p_])) % 3
        idx = np.zeros(len(V), dtype=np.int64)
        for j, f in enumerate(free): idx = idx * 3 + V[:, f]
        return idx, T
    return reps, reduce, dim


eR, ered, de = coset_space(SA)          # onsite cosets, 27
cR, cred, dc = coset_space(SB)          # hopping cosets, 2187
viol_e = ((eR @ SB.T) % 3 != 0).sum(1).astype(float)
viol_c = ((cR @ SA.T) % 3 != 0).sum(1).astype(float)
DIM = de * de * dc
print(f"onsite cosets {de}, hopping cosets {dc}, total dimension {DIM}", flush=True)
# shift tables
E_to, E_t = {}, {}
for i in range(n):
    for s in (1, 2):
        V = eR.copy(); V[:, i] = (V[:, i] + s) % 3; idx, T = ered(V); E_to[(i, s)] = idx; E_t[(i, s)] = T
C_to = {}
for i in range(n):
    for s in (1, 2):
        V = cR.copy(); V[:, i] = (V[:, i] + s) % 3; idx, _ = cred(V); C_to[(i, s)] = idx
# phase w^{-t.c} for onsite move (depends on e-coset index, move, and c)
tdotc = {k: (E_t[k] @ cR.T) % 3 for k in E_t}          # (de, dc)
diag = (viol_e[:, None, None] + viol_e[None, :, None] + 2 * viol_c[None, None, :]).reshape(-1)


def make_matvec(g, h, theta):
    def mv(x):
        X = x.reshape(de, de, dc); Y = diag.reshape(de, de, dc) * X
        if g:
            for (i, s), to in E_to.items():
                ph = w ** (-tdotc[(i, s)])                                 # (de, dc) block A phase
                Y[to, :, :] += -g * (ph[:, None, :] * X)                    # block A: X[eA, eB, c] -> Y[to[eA], eB, c]
                phB = w ** (+tdotc[(i, s)])
                Y[:, to, :] += -g * (phB[None, :, :] * X)                   # block B
        if h:
            for (i, s), to in C_to.items():
                sgn = 1 if s == 1 else -1
                ph = w ** (sgn * ((eR[:, i][:, None] - eR[:, i][None, :]) % 3)) * np.exp(1j * sgn * theta[i])
                Y[:, :, to] += -h * (ph[:, :, None] * X)
        return Y.reshape(-1)
    return mv


def build_csr(g, h, theta):
    idx = np.arange(DIM).reshape(de, de, dc)
    H = sps.diags(diag.astype(complex), format="csr")
    eA = np.arange(de)
    for (i, s_), to in E_to.items():
        ph = w ** (-tdotc[(i, s_)])                                        # (de, dc)
        src = idx.reshape(-1)
        dstA = idx[to][:, :, :].reshape(-1)                                # target index for block-A move: (to[eA], eB, c)
        valA = (-g * np.broadcast_to(ph[:, None, :], (de, de, dc))).reshape(-1)
        dstB = idx[:, to, :].reshape(-1)
        valB = (-g * np.broadcast_to((w ** (+tdotc[(i, s_)]))[None, :, :], (de, de, dc))).reshape(-1)
        H = H + sps.csr_matrix((valA, (dstA, src)), shape=(DIM, DIM)) + sps.csr_matrix((valB, (dstB, src)), shape=(DIM, DIM))
    for (i, s_), to in C_to.items():
        sgn = 1 if s_ == 1 else -1
        ph = w ** (sgn * ((eR[:, i][:, None] - eR[:, i][None, :]) % 3)) * np.exp(1j * sgn * theta[i])
        dst = idx[:, :, to].reshape(-1); val = (-h * np.broadcast_to(ph[:, :, None], (de, de, dc))).reshape(-1)
        H = H + sps.csr_matrix((val, (dst, idx.reshape(-1))), shape=(DIM, DIM))
    return H.tocsr()


code_idx = None


def low_levels_lobpcg(g, h, theta, k=27):
    global code_idx
    H = build_csr(g, h, theta)
    herm = float(abs(H - H.getH()).max())
    if code_idx is None:
        code_idx = np.where(diag == 0)[0]
    X0 = np.zeros((DIM, len(code_idx)), complex); X0[code_idx, np.arange(len(code_idx))] = 1
    X0 += 1e-3 * (np.random.default_rng(3).normal(size=X0.shape))
    d = diag.copy(); Minv = sps.diags(1.0 / (d + 0.5))
    vals, vecs = lobpcg(H, X0, M=Minv, largest=False, tol=1e-9, maxiter=300)
    return np.sort(vals.real), herm


def low_levels(g, h, theta, k=27):
    mv = make_matvec(g, h, theta)
    H = LinearOperator((DIM, DIM), matvec=mv, dtype=complex)
    x = np.random.default_rng(0).normal(size=DIM) + 1j * np.random.default_rng(1).normal(size=DIM)
    y = mv(x); hermit = abs(np.vdot(x, y) - np.vdot(y, x)) / abs(np.vdot(x, y))
    vals = eigsh(H, k=k, which="SA", tol=1e-11, ncv=90, maxiter=4000, return_eigenvectors=False)
    return np.sort(vals.real), hermit


def heff_levels(E0, gm, J, phi):
    I3 = np.eye(3); Xs = np.roll(I3, 1, axis=0); Zd = np.diag(w ** np.arange(3))
    kron = lambda *ms: __import__("functools").reduce(np.kron, ms)
    H = E0 * np.eye(27) - gm * (kron(Xs + Xs.T, I3, I3) + kron(I3, Xs + Xs.T, I3))
    T = J * np.exp(1j * phi) * kron(Zd, Zd.conj(), Xs)                      # hopping shifts the link logical with phase w^{lA - lB}
    H = H - (T + T.conj().T)
    return np.sort(np.linalg.eigvalsh(H))


def fit(levels):
    def res(p): return heff_levels(p[0], p[1], p[2], p[3]) - levels
    best = None
    for phi0 in (0.0, 1.0, 2.0):
        o = least_squares(res, [levels.mean(), (levels.max() - levels.min()) / 8, (levels.max() - levels.min()) / 20, phi0])
        if best is None or o.cost < best.cost: best = o
    return dict(E0=best.x[0], g_m=abs(best.x[1]), J=abs(best.x[2]), phi=best.x[3] % (2 * np.pi), rms=float(np.sqrt(np.mean(best.fun ** 2))))


if __name__ == "__main__":
    zero = np.zeros(n)
    cage = np.zeros(n); cage[3] = 2 * np.pi / 3; cage[6] = 4 * np.pi / 3     # block j gets omega^j (one site per block)
    import sys
    path = os.path.join(ROOT, "data", "explore_pass12780_simultaneous.json")
    out = json.load(open(path)) if os.path.exists(path) else dict(dimension=DIM, rows=[])
    done = {(r["g"], r["phases"]) for r in out["rows"]}
    glist = [float(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [0.1, 0.15, 0.2, 0.25]
    for g in glist:
        for lab, th in (("no phase", zero), ("Z3 caged", cage)):
            if (g, lab) in done: continue
            t0 = time.time()
            lev, herm = low_levels_lobpcg(g, g, th); f = fit(lev)
            row = dict(g=g, phases=lab, levels=lev.tolist(), hermiticity=float(herm), **f, seconds=time.time() - t0)
            out["rows"].append(row)
            print(f"g=h={g} [{lab}]: simultaneous g_m {f['g_m']:.4e}  |J| {f['J']:.4e}  ratio {f['g_m']/max(f['J'],1e-300):.3g}  fit rms {f['rms']:.1e}  "
                  f"(herm {herm:.0e}, {row['seconds']:.0f}s)", flush=True)
            json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12780_simultaneous.json"), "w"), indent=1)
