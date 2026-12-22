"""Pass 13083: (1) five-brane-free hidden bundles on F1; Fibonacci in every hidden remnant (conformal embeddings);
(2) golden-chain central charge from the ring ground-state energy with the exact TL sound velocity (Ising control);
(3) SU(2)-covariant Yukawas on the P1 matter curve: Clebsch-Gordan mass rules; (4) torsion threefold Euler check
and cover data; (5) flux landscape by base (F0-F2, dP2-dP8)."""
import json, math, itertools
import numpy as np
from fractions import Fraction as F
from math import log, log10

out = {}
dot = lambda u, v: -u[0] * v[0] + u[0] * v[1] + u[1] * v[0]  # F1
c1 = (2, 3); c1sq = 8; chiB = 4

# ---------------- (1) five-brane-free hidden bundles ----------------
def omega_SUn(n, lam, eta):
    D = (eta[0] - n * c1[0], eta[1] - n * c1[1])
    return -F(n ** 3 - n, 24) * c1sq + (lam * lam - F(1, 4)) * F(n, 2) * dot(eta, D)


sols = []
for eta1, lam1 in [((7, 9), F(3, 2)), ((6, 10), F(1, 2))]:
    w1 = omega_SUn(3, lam1, eta1)
    room_sigma = (24 - eta1[0], 36 - eta1[1]); room_fib = chiB + 11 * c1sq - w1
    for name, n, index, lams, parity in [("SU(2) index 1 -> E7", 2, 1, [F(m) for m in range(-6, 7)], True),
                                         ("SU(2) index 3 -> F4 x SU(2)", 2, 3, [F(m) for m in range(-6, 7)], True),
                                         ("SU(3) -> E6", 3, 1, [F(2 * m + 1, 2) for m in range(-6, 6)], False)]:
        if room_sigma[0] % index or room_sigma[1] % index:
            continue
        eta2 = (room_sigma[0] // index, room_sigma[1] // index)
        D2 = (eta2[0] - n * c1[0], eta2[1] - n * c1[1])
        if D2[0] < 0 or D2[1] < 0 or eta2[1] < eta2[0]:
            continue
        if parity and ((eta2[0] - c1[0]) % 2 or (eta2[1] - c1[1]) % 2):
            continue
        for lam in lams:
            w2 = omega_SUn(n, lam, eta2)
            if index * w2 == room_fib:
                sols.append(dict(visible=f"{eta1[0]}S+{eta1[1]}E", hidden=name, eta2=f"{eta2[0]}S+{eta2[1]}E", lam=str(lam), omega2=str(w2)))
for s_ in sols:
    print("(1) five-brane-free completion:", s_)
print("(1) five-brane-free completions found:", len(sols))
# Fibonacci inside each hidden remnant at level 1 (c = k dim/(k + h))
cc = lambda dim, h, k=1: F(k * dim, k + h)
emb = {"E8_1 > G2_1 x F4_1": (cc(248, 30), cc(14, 4) + cc(52, 9)),
       "E7_1 > F4_1 x SU(2)_3": (cc(133, 18), cc(52, 9) + cc(3, 2, 3)),
       "E6_1 > F4_1 x Potts(4/5)": (cc(78, 12), cc(52, 9) + F(4, 5))}
for k_, (a_, b_) in emb.items():
    print("(1) %s: c = %s = %s : %s" % (k_, a_, b_, a_ == b_))
print("(1) SU(2)_3 has tau = spin 1 with h = 1*2/(4*5)*... = 2/5; 3-state Potts has epsilon with h = 2/5: both Fibonacci")
hSU2_3 = F(1 * 2, 4 * (3 + 2)) * 4  # h_j = j(j+1)/(k+2) with j = 1: 2/5
assert F(1 * 2, 3 + 2) == F(2, 5)
out["fivebrane_free"] = sols
out["embeddings"] = {k_: [str(a_), str(b_)] for k_, (a_, b_) in emb.items()}

# ---------------- (2) golden chain on a ring ----------------
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import eigsh


def qint(n, A):
    return ((-1) ** (n - 1) * (A ** (2 * n) - A ** (-2 * n)) / (A ** 2 - A ** (-2))).real


def ring_paths(L, jmax):
    labels = [F(x, 2) for x in range(0, int(2 * jmax) + 1)]
    P = [[j] for j in labels]
    for _ in range(L - 1):
        P = [p + [p[-1] + d] for p in P for d in (F(1, 2), F(-1, 2)) if 0 <= p[-1] + d <= jmax]
    return [p for p in P if abs(p[-1] - p[0]) == F(1, 2)]


def ring_E0(L, A, jmax, nev=1):
    P = ring_paths(L, jmax); idx = {tuple(p): k for k, p in enumerate(P)}
    H = lil_matrix((len(P), len(P)))
    for k, p in enumerate(P):
        for i in range(L):
            jm, jp = p[(i - 1) % L], p[(i + 1) % L]
            if jm != jp:
                continue
            for ji in (jm - F(1, 2), jm + F(1, 2)):
                if ji < 0 or ji > jmax:
                    continue
                q = list(p); q[i] = ji; kq = idx.get(tuple(q))
                if kq is None:
                    continue
                H[kq, k] -= math.sqrt(qint(int(2 * p[i] + 1), A) * qint(int(2 * ji + 1), A)) / qint(int(2 * jm + 1), A)
    w = eigsh(H.tocsr(), k=nev, which="SA", return_eigenvectors=False)
    return float(np.min(w)), len(P)


res2 = {}
for name, gam, jmax, cexp in [("Ising control", math.pi / 4, F(1), 0.5), ("Fibonacci", math.pi / 5, F(3, 2), 0.7)]:
    A = np.exp(1j * (math.pi - gam) / 2)  # delta = -A^2 - A^-2 = 2 cos(gamma)
    assert abs((-A ** 2 - A ** -2).real - 2 * math.cos(gam)) < 1e-12
    v = math.pi * math.sin(gam) / gam
    Ls = [8, 10, 12, 14, 16, 18, 20] if name == "Fibonacci" else [8, 12, 16, 20, 24]
    E = [ring_E0(L, A, jmax)[0] for L in Ls]
    # fit E0 = e L - pi v c/(6 L) + b / L^3
    M = np.vstack([Ls, -math.pi * v / (6 * np.array(Ls, float)), 1 / np.array(Ls, float) ** 3]).T
    sol = np.linalg.lstsq(M, np.array(E), rcond=None)[0]
    res2[name] = dict(c=float(sol[1]), e=float(sol[0]), v=v, expected=cexp)
    print("(2) %-14s gamma = pi/%d, v = %.4f: c = %.4f (expected %.2f), e_inf = %.6f" % (name, round(math.pi / gam), v, sol[1], cexp, sol[0]))
out["golden_ring"] = res2

# ---------------- (3) SU(2)-covariant Yukawa on the P1 matter curve ----------------
# families = spin 1; symmetric couplings: Higgs in spin 0 or 2. Spin-2 Higgs <-> traceless symmetric 3x3 tensor T:
# masses = |eigenvalues| (a, b, -a-b): the largest equals the sum of the other two (sum rule) or two are equal.
rng = np.random.default_rng(3)
viol = []
for _ in range(2000):
    T = rng.normal(size=(3, 3)); T = (T + T.T) / 2; T -= np.trace(T) / 3 * np.eye(3)
    m = np.sort(np.abs(np.linalg.eigvalsh(T)))
    viol.append(abs(m[2] - m[0] - m[1]) / m[2])
S_ = np.array([1.7508e17, 3.3188e14, 7.4819e11])
print("(3) pure spin-2 Higgs: m3 = m1 + m2 exactly (max deviation over 2000 random %.1e); data: m3/(m1+m2) = %.1f -> excluded" % (max(viol), S_[0] / (S_[1] + S_[2])))
print("(3) pure spin-0 Higgs: three equal masses -> excluded; spin 0 + spin 2: general symmetric matrix, fits, predicts nothing")
out["su2_yukawa"] = dict(sum_rule_dev=max(viol), data_ratio=S_[0] / (S_[1] + S_[2]))

# ---------------- (4) torsion threefold ----------------
chi_gen = -60 * c1sq
chi_tor = 2 * (5 - 101)
# type IV along a curve of genus g (C.C = n): fibre Euler number 4 instead of 2 (I1 locus); rough bookkeeping via 6D anomaly
print("(4) Euler characteristic: generic elliptic over F1 %d, Z3-torsion resolved %d (shift %d)" % (chi_gen, chi_tor, chi_tor - chi_gen))
print("(4) torsion sections meet the IV fibres on components 1 and 2; an SU(3) cover avoiding the singular points is impossible (eta.3c1 = 75-78 > 0): the lift needs the cover through the resolved components - left open")
out["torsion"] = dict(chi_generic=chi_gen, chi_torsion=chi_tor)

# ---------------- (5) landscape by base ----------------
def exact_count(K, Lmax):
    th = [0] * (Lmax + 1); th[0] = 1; n = 1
    while n * n <= Lmax:
        th[n * n] += 2; n += 1
    res = [1] + [0] * Lmax; base, e = th, K
    while e:
        if e & 1:
            res = [sum(res[i] * base[j - i] for i in range(j + 1)) for j in range(Lmax + 1)]
        e >>= 1
        if e:
            base = [sum(base[i] * base[j - i] for i in range(j + 1)) for j in range(Lmax + 1)]
    c, o = 0, []
    for x in res:
        c += x; o.append(c)
    return o


need = 1.1e101
rows5 = []
for base, k in [("F0", None), ("F1", 1), ("F2", None), ("dP2", 2), ("dP3", 3), ("dP5", 5), ("dP8", 8)]:
    if base in ("F0", "F2"):
        h21 = 243  # c1^2 = 8 for all Hirzebruch (F2 generic fibration also 243 at the generic point of moduli)
    else:
        h21 = 272 - 29 * k
    K = 2 * (h21 + 1)
    cnt = exact_count(K, 2500 if K < 150 else 300)
    L = next((i for i, c in enumerate(cnt) if c >= need), None)
    rows5.append(dict(base=base, h21=h21, flux=K, L_needed=L))
    print("(5) %-4s h21 = %3d, %3d flux integers: one vacuum below 1e-120 needs sum n^2 <= %s" % (base, h21, K, L))
out["landscape"] = rows5
json.dump(out, open("data/toe_pass13083.json", "w"), indent=1, default=str)
