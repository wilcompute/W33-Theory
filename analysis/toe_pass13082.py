"""Pass 13082: corrected FMW integrality (n odd: lambda in Z+1/2, no eta condition; n even: lambda in Z with eta = c1
mod 2, or lambda in Z+1/2 with c1 even), which corrects Passes 13080-81; (1) three-family SU(3) covers with SMOOTH
matter curves on F_r and dP_k; (2) Froggatt-Nielsen naturalness of the family charges (0,1,2); (3) five-brane moduli;
(4) the visible cover against the torsion singularities; (5) a seven-strand two-photon target; (6) hidden SU(2) redone with the corrected parity.
A golden-chain central-charge extraction was attempted but failed its Ising control (0.3 vs 0.5) and is not included."""
import json, math, itertools
import numpy as np
from fractions import Fraction as F

out = {}
rng = np.random.default_rng(17)

# ---------------- (1) covers on F_r and dP_k ----------------
def Fr_dot(r):
    return lambda u, v: -r * u[0] * v[0] + u[0] * v[1] + u[1] * v[0]


def Fr_nef(r, D):  # aS + bE nef iff a >= 0 and b >= r a
    return D[0] >= 0 and D[1] >= r * D[0]


def Fr_eff(D):
    return D[0] >= 0 and D[1] >= 0


res1 = []
for r in (0, 1, 2):
    dot = Fr_dot(r); c1 = (2, r + 2)
    for a in range(0, 25):
        for b in range(0, 12 * (r + 2) + 1):
            eta = (a, b); D = (a - 3 * c1[0], b - 3 * c1[1])
            if not (Fr_eff(D) and Fr_nef(r, eta)) or D == (0, 0):
                continue
            I = dot(eta, D)
            for m in range(-4, 4):
                lam = F(2 * m + 1, 2)
                if lam * I == 3 and Fr_eff((24 - a, 12 * (r + 2) - b)):
                    smooth = D in ((1, 0), (0, 1)) or (Fr_nef(r, D) and dot(D, D) > 0)
                    g = 1 + (dot(D, D) - dot(c1, D)) // 2
                    res1.append(dict(base=f"F{r}", eta=f"{a}S+{b}E", lam=str(lam), D=f"{D[0]}S+{D[1]}E", D2=dot(D, D), genus=g, smooth_reduced=smooth))
# del Pezzo dP_k: classes (a; b1..bk) = aH - sum b_i E_i, D.D' = a a' - sum b b'
def minus_one_curves(k):
    cs = []
    for a in range(0, 4):
        for bs in itertools.product(range(0, 3), repeat=k):
            if a * a - sum(x * x for x in bs) == -1 and 3 * a - sum(bs) == 1:
                cs.append((a,) + bs)
    cs += [tuple([0] + [-1 if j == i else 0 for j in range(k)]) for i in range(k)]  # E_i itself: a=0, b_i=-1
    return [c for c in cs if c[0] >= 0]


def dPdot(u, v):
    return u[0] * v[0] - sum(x * y for x, y in zip(u[1:], v[1:]))


for k in (2, 3, 5, 8):
    curves = minus_one_curves(k)
    c1 = (3,) + (1,) * k
    nef = lambda D: all(dPdot(D, C) >= 0 for C in curves)
    found = []
    # D = eta - 3 c1 effective & either a (-1)-curve (I = 2, lambda = 3/2) or a conic class (D^2 = 0, c1.D = 2: I = 6, lambda = 1/2)
    conics = [(1,) + tuple(1 if j == i else 0 for j in range(k)) for i in range(k)]  # H - E_i
    for D, lam in [(curves[0], F(3, 2)), (conics[0], F(1, 2))]:
        eta = tuple(3 * c + d for c, d in zip(c1, D))
        I = dPdot(eta, D)
        ok = nef(eta) and lam * I == 3
        hidden = tuple(12 * c - e for c, e in zip(c1, eta))
        found.append(dict(base=f"dP{k}", D=str(D), D2=dPdot(D, D), c1D=dPdot(c1, D), eta=str(eta), I=I, lam=str(lam), eta_nef=nef(eta), three=ok, hidden_room_nef=nef(hidden)))
    res1 += found
for r_ in res1:
    print("(1)", r_)
out["covers"] = res1

# ---------------- (2) Froggatt-Nielsen naturalness of charges (0,1,2) ----------------
def steps(Y):
    s = np.linalg.svd(Y, compute_uv=False)
    return math.log(s[0] / s[1]), math.log(s[1] / s[2])
from scipy.optimize import brentq
ratios = []
for _ in range(4000):
    c = np.exp(rng.normal(0, 0.5, (3, 3))) * np.exp(2j * np.pi * rng.uniform(size=(3, 3)))
    f = lambda le: steps(np.array([[c[i, j] * math.exp(-le * (i + j)) for j in range(3)] for i in range(3)]))[0] - 6.269
    try:
        le = brentq(f, 0.5, 8)
    except ValueError:
        continue
    s1, s2 = steps(np.array([[c[i, j] * math.exp(-le * (i + j)) for j in range(3)] for i in range(3)]))
    ratios.append(s2 / s1)
ratios = np.array(ratios)
p_two = np.mean(np.abs(ratios - 1) >= abs(0.973 - 1))
print("(2) FN charges (0,1,2), O(1) coefficients (log-normal 0.5, random phases), step1 fixed: ratio median %.3f, 68%% [%.3f, %.3f]; P(|r-1| >= 0.027) = %.2f" % (np.median(ratios), *np.percentile(ratios, [16, 84]), p_two))
out["fn"] = dict(n=len(ratios), median=float(np.median(ratios)), q16=float(np.percentile(ratios, 16)), q84=float(np.percentile(ratios, 84)), p_measured_or_further=float(p_two))

# ---------------- (3) five-brane moduli ----------------
d1 = Fr_dot(1); KB = (-2, -3)
h0F1 = lambda a, b: sum(max(0, b - i + 1) for i in range(0, a + 1)) if a >= 0 and b >= 0 else 0
for W in [(4, 6), (4, 0)]:
    g = 1 + (d1(W, W) + d1(KB, W)) // 2 if W != (4, 0) else None
    print("(3) five-brane on base curve %dS+%dE: genus %s, deformations dim|W| = %d" % (W[0], W[1], g, h0F1(*W) - 1))
print("(3) each fibre-wrapping five-brane: genus 1 -> one U(1) vector, base position (2 complex) + interval position; 28-100 of them -> 28-100 U(1)s")
out["fivebranes"] = dict(base_4S6E_genus=1 + (d1((4, 6), (4, 6)) + d1(KB, (4, 6))) // 2, base_4S6E_deform=h0F1(4, 6) - 1)

# ---------------- (4) visible cover vs torsion singular curve ----------------
for etas in [(8, 9), (7, 9), (6, 10)]:
    meet = d1(etas, (6, 9))
    print("(4) cover 3 sigma + (%dS+%dE) meets the type-IV singular curve (over a3 = 0, class 3c1) in %d points: resolution needed" % (etas[0], etas[1], meet))
out["torsion_meet"] = {f"{a}S+{b}E": d1((a, b), (6, 9)) for a, b in [(8, 9), (7, 9), (6, 10)]}

# ---------------- (5) seven-strand target ----------------
def qint(n, A):
    return (-1) ** (n - 1) * (A ** (2 * n) - A ** (-2 * n)) / (A ** 2 - A ** (-2))


def paths(n, jmax):
    P = [[F(0)]]
    for _ in range(n):
        P = [p + [p[-1] + d] for p in P for d in (F(1, 2), F(-1, 2)) if 0 <= p[-1] + d <= jmax]
    return P


def bracket(word, n, A, jmax):
    P = paths(n, jmax); idx = {tuple(p): m for m, p in enumerate(P)}
    E = []
    for i in range(1, n):
        M = np.zeros((len(P), len(P)), complex)
        for p in P:
            if p[i - 1] != p[i + 1]:
                continue
            for q in P:
                if q[:i] == p[:i] and q[i + 1:] == p[i + 1:]:
                    M[idx[tuple(q)], idx[tuple(p)]] = qint(int(2 * q[i] + 1), A) / qint(int(2 * p[i - 1] + 1), A)
        E.append(M)
    Sg = [A * np.eye(len(P)) + e / A for e in E]
    M = np.eye(len(P), dtype=complex)
    for ch in word:
        M = M @ (Sg[abs(ch) - 1] if ch > 0 else np.linalg.inv(Sg[abs(ch) - 1]))
    return sum(qint(int(2 * p[-1] + 1), A) * M[m, m] for m, p in enumerate(P)) / qint(2, A), len(P)


Af = np.exp(2j * math.pi / 5)
word = [1, 1, 2, -3, 4, 6, 6, -5, 2, 3]  # crossing generators (4, 5) appear twice in total
full, _ = bracket(word, 7, Af, 99); trunc, dim = bracket(word, 7, Af, F(3, 2))
cross = sum(1 for x in word if abs(x) in (4, 5))
print("(5) 7-strand target %s: crossing gates %d, register dim %d, bracket (truncated) %s = full %s: %s; settings 2 x %d = %d" % (word, cross, dim, np.round(trunc, 5), np.round(full, 5), np.isclose(trunc, full), dim, 2 * dim))
out["target7"] = dict(word=word, crossing=cross, dim=dim, bracket=str(complex(trunc)), agrees=bool(np.isclose(trunc, full)))

# ---------------- (6) hidden SU(2) redone with the corrected parity (n = 2, c1(F1) odd: lambda in Z, eta_W = c1 mod 2) ----
c1sq = 8; chiB = 4
hid = []
for eta1, lam1, I1 in [((7, 9), F(3, 2), 2), ((6, 10), F(1, 2), 6)]:
    omega1 = -F(24, 24) * c1sq + (lam1 * lam1 - F(1, 4)) * F(3, 2) * I1
    room = chiB + 11 * c1sq - omega1
    for a_ in range(4, 25, 2):
        for b_ in range(7, 37, 2):
            etaW = (a_, b_); r2 = (a_ - 4, b_ - 6)
            if r2[0] < 0 or r2[1] < 0 or b_ < a_:
                continue
            W5 = (24 - eta1[0] - 3 * a_, 36 - eta1[1] - 3 * b_)
            if W5[0] < 0 or W5[1] < 0:
                continue
            I2 = d1(etaW, r2)
            for lam in (0, 1, -1):
                omegaW = -F(6, 24) * c1sq + (F(lam * lam) - F(1, 4)) * I2
                if omegaW.denominator != 1:
                    continue
                fib = room - 3 * omegaW
                if fib >= 0:
                    hid.append(dict(visible=f"{eta1[0]}S+{eta1[1]}E", etaW=f"{a_}S+{b_}E", lam=lam, W5_base=f"{W5[0]}S+{W5[1]}E", W5_fibres=str(fib)))
for h_ in hid:
    print("(6) hidden (corrected parity):", h_)
out["hidden_corrected"] = hid
json.dump(out, open("data/toe_pass13082.json", "w"), indent=1, default=str)
