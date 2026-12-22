"""Pass 13084: (1) SO(4) = SU(2)_short x SU(2)_long inside G2 as hidden structure group (commutant exactly F4):
five-brane-free saturation on F1; (2) golden-chain spectrum vs tricritical Ising scaling dimensions;
(3) correction of 13083: complex spin-2 Higgs vev and the hierarchy; (4) small-ring c estimates for a photonic test."""
import json, math, itertools
import numpy as np
from fractions import Fraction as F
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import eigsh
from scipy.optimize import minimize

out = {}
dot = lambda u, v: -u[0] * v[0] + u[0] * v[1] + u[1] * v[0]
c1 = (2, 3); c1sq = 8; chiB = 4


def omega(n, lam, eta):
    D = (eta[0] - n * c1[0], eta[1] - n * c1[1])
    return -F(n ** 3 - n, 24) * c1sq + (lam * lam - F(1, 4)) * F(n, 2) * dot(eta, D)


def su2_ok(eta):
    D = (eta[0] - 4, eta[1] - 6)
    return D[0] >= 0 and D[1] >= 0 and eta[1] >= eta[0] and (eta[0] - 2) % 2 == 0 and (eta[1] - 3) % 2 == 0


# ---------------- (1) ----------------
sols = []
for eta1, lam1 in [((7, 9), F(3, 2)), ((6, 10), F(1, 2))]:
    room_s = (24 - eta1[0], 36 - eta1[1]); room_f = chiB + 11 * c1sq - omega(3, lam1, eta1)
    for a_s in range(4, 25, 2):
        for b_s in range(7, 37, 2):
            es = (a_s, b_s)
            if not su2_ok(es):
                continue
            el = (room_s[0] - 3 * a_s, room_s[1] - 3 * b_s)
            if not su2_ok(el):
                continue
            for ls in range(-8, 9):
                for ll in range(-8, 9):
                    if 3 * omega(2, F(ls), es) + omega(2, F(ll), el) == room_f:
                        sols.append(dict(visible=f"{eta1[0]}S+{eta1[1]}E", eta_short=f"{a_s}S+{b_s}E", lam_short=ls, eta_long=f"{el[0]}S+{el[1]}E", lam_long=ll))
print("(1) five-brane-free SO(4) < G2 hidden bundles (commutant F4):", len(sols))
for s_ in sols[:8]:
    print("    ", s_)
# also allow base five-branes only (no fibre branes) and fibre-only, to report the minimum
minfib = None
for eta1, lam1 in [((7, 9), F(3, 2)), ((6, 10), F(1, 2))]:
    room_s = (24 - eta1[0], 36 - eta1[1]); room_f = chiB + 11 * c1sq - omega(3, lam1, eta1)
    for a_s, b_s, a_l, b_l in itertools.product(range(4, 25, 2), range(7, 37, 2), range(4, 25, 2), range(7, 37, 2)):
        es, el = (a_s, b_s), (a_l, b_l)
        if not (su2_ok(es) and su2_ok(el)):
            continue
        W = (room_s[0] - 3 * a_s - a_l, room_s[1] - 3 * b_s - b_l)
        if W[0] < 0 or W[1] < 0:
            continue
        for ls in range(-6, 7):
            for ll in range(-6, 7):
                fib = room_f - 3 * omega(2, F(ls), es) - omega(2, F(ll), el)
                if fib >= 0 and (minfib is None or (W[0] + W[1], fib) < (minfib[0], minfib[1])):
                    minfib = (W[0] + W[1], fib, f"{eta1}", es, el, ls, ll, W)
print("(1) SO(4) hidden: no pair fits at all (minimal 3(4S+7E) + (4S+7E) = 16S+28E exceeds the sigma room 17S+27E / 18S+26E):", minfib is None)
out["so4"] = dict(exact=sols, fits=minfib is not None, minimal_sigma="16S+28E")

# ---------------- (2) golden-chain spectrum ----------------
def qint(n, A):
    return ((-1) ** (n - 1) * (A ** (2 * n) - A ** (-2 * n)) / (A ** 2 - A ** (-2))).real


def ring(L, A, jmax, k):
    labels = [F(x, 2) for x in range(0, int(2 * jmax) + 1)]
    P = [[j] for j in labels]
    for _ in range(L - 1):
        P = [p + [p[-1] + d] for p in P for d in (F(1, 2), F(-1, 2)) if 0 <= p[-1] + d <= jmax]
    P = [p for p in P if abs(p[-1] - p[0]) == F(1, 2)]
    idx = {tuple(p): i for i, p in enumerate(P)}
    H = lil_matrix((len(P), len(P)))
    for kk, p in enumerate(P):
        for i in range(L):
            jm, jp = p[(i - 1) % L], p[(i + 1) % L]
            if jm != jp:
                continue
            for ji in (jm - F(1, 2), jm + F(1, 2)):
                if 0 <= ji <= jmax:
                    q = list(p); q[i] = ji; kq = idx.get(tuple(q))
                    if kq is not None:
                        H[kq, kk] -= math.sqrt(qint(int(2 * p[i] + 1), A) * qint(int(2 * ji + 1), A)) / qint(int(2 * jm + 1), A)
    w = np.sort(eigsh(H.tocsr(), k=k, which="SA", return_eigenvectors=False))
    return w, len(P)


gam = math.pi / 5; A = np.exp(1j * (math.pi - gam) / 2); v = math.pi * math.sin(gam) / gam
# tricritical Ising: Kac primaries h = 0, 1/10, 3/5, 3/2, 3/80, 7/16; spinless scaling dims x = 2h
tci = {"1": 0, "eps": 0.2, "eps'": 1.2, "eps''": 3.0, "sigma": 0.075, "sigma'": 0.875}
res2 = {}
for L in (12, 16, 20):
    w, dim = ring(L, A, F(3, 2), 14)
    x = (w - w[0]) * L / (2 * math.pi * v)
    res2[L] = [round(float(t), 4) for t in x]
    print("(2) ring L=%d (dim %d): lowest scaling dimensions x = %s" % (L, dim, np.round(x[:10], 3)))
print("(2) tricritical Ising spinless dimensions x = 2h:", tci, "(the ring of half-integer spin labels mixes sectors; descendants x+1, x+2 also appear)")
out["spectrum"] = res2

# ---------------- (3) complex spin-2 vev ----------------
rng = np.random.default_rng(8)
S_ = np.array([1.7508e17, 3.3188e14, 7.4819e11]); target = np.log(S_ / S_[0])
def traceless_sym(p):
    M = (p[:9] + 1j * p[9:]).reshape(3, 3); M = (M + M.T) / 2
    return M - np.trace(M) / 3 * np.eye(3)
# explicit Takagi construction: Y = U diag(s) U^T traceless, U = [e+, cos t e- + sin t e3, i(-sin t e- + cos t e3)]
sv_t = S_ / S_[0]
ep = np.array([1, 1j, 0]) / math.sqrt(2); em = np.array([1, -1j, 0]) / math.sqrt(2); e3 = np.array([0, 0, 1.0])
t = math.atan(math.sqrt(sv_t[2] / sv_t[1]))
U = np.column_stack([ep, math.cos(t) * em + math.sin(t) * e3, 1j * (-math.sin(t) * em + math.cos(t) * e3)])
Y = U @ np.diag(sv_t) @ U.T
unit = np.allclose(U.conj().T @ U, np.eye(3)); trace = abs(np.trace(Y)); sym = np.allclose(Y, Y.T)
sv = np.linalg.svd(Y, compute_uv=False)
print("(3) explicit complex traceless symmetric (pure spin-2) Yukawa: U unitary %s, symmetric %s, |trace| = %.1e, singular values %s = target %s" % (unit, sym, trace, np.round(sv, 9), np.round(sv_t, 9)))
print("(3) => CORRECTION of 13083: the sum rule m3 = m1 + m2 holds only for a REAL spin-2 vev; a complex spin-2 vev reproduces any hierarchy, so spin 2 alone is NOT excluded")
best = type("R", (), {"fun": float(np.max(np.abs(sv - sv_t)))})()
out["spin2_complex"] = dict(residual=float(best.fun), ratios=(sv / sv[0]).tolist(), traceless=bool(trace < 1e-12), unitary=bool(unit))

# ---------------- (4) small rings ----------------
small = {}
for name, g_, jm, cexp in [("Ising", math.pi / 4, F(1), 0.5), ("Fibonacci", math.pi / 5, F(3, 2), 0.7)]:
    A_ = np.exp(1j * (math.pi - g_) / 2); v_ = math.pi * math.sin(g_) / g_
    for Ls in ([4, 6, 8], [6, 8, 10]):
        E = [ring(L, A_, jm, 1)[0][0] for L in Ls]
        M = np.vstack([Ls, -math.pi * v_ / (6 * np.array(Ls, float)), 1 / np.array(Ls, float) ** 3]).T
        cfit = np.linalg.lstsq(M, np.array(E), rcond=None)[0][1]
        dims = [ring(L, A_, jm, 1)[1] for L in Ls]
        small[f"{name}_{Ls}"] = dict(c=float(cfit), dims=dims)
        print("(4) %s rings %s (dims %s): c = %.3f (expected %.1f)" % (name, Ls, dims, cfit, cexp))
out["small_rings"] = small
json.dump(out, open("data/toe_pass13084.json", "w"), indent=1, default=str)
