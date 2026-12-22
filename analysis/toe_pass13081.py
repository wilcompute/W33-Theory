"""Pass 13081: (1) hidden G2 bundle on F1: which constructions give commutant F4, and the anomaly budget;
(2) the Z3-torsion locus y^2 + a1 xy + a3 y = x^3 over F1: Kodaira fibres, gauge group, 6D anomaly, Hodge numbers;
(3) spectral-cover conditions for eta = 8S + 9E; (4) matter curve and the Yukawa texture of three families on P1;
(5) seven-strand two-photon register: exact brackets and count rates."""
import json, math, itertools
import numpy as np
from fractions import Fraction as F

out = {}
# intersection on F1: S^2 = -1, S.E = 1, E^2 = 0
dot = lambda u, v: -u[0] * v[0] + u[0] * v[1] + u[1] * v[0]
c1 = (2, 3); KB = (-2, -3)
h0 = lambda a, b: sum(max(0, b - i + 1) for i in range(0, a + 1)) if a >= 0 and b >= 0 else 0  # F1

# ---------------- (1) hidden G2 ----------------
spin_index = lambda j: F(2, 3) * j * (j + 1) * (2 * j + 1)  # Dynkin index of spin-j irrep (doublet = 1)
idx7 = 2  # Dynkin index of the 7 of G2 in the normalisation where the SU(2) doublet has 1 (long roots length^2 = 2)
principal = spin_index(3) / idx7  # 7 -> spin 3 under the principal sl2
short = (spin_index(F(1, 2)) * 2 + spin_index(1)) / idx7  # 7 -> 2 + 2 + 3 under the short-root SU(2)
print("(1) embedding index in G2: principal SU(2) %s, short-root SU(2) %s, long-root SU(2) 1" % (principal, short))
# commutants in E8 (via 248 = (14,1) + (1,52) + (7,26)): principal sl2 leaves no singlets in 14 or 7 -> F4 exactly;
# short-root SU(2): 14 -> (3,1) + (1,3) + (4,2) under SU(2)_s x SU(2)_l; singlets of SU(2)_s inside 14: the SU(2)_l (3), inside 7: none
print("(1) principal SU(2): commutant F4, but instanton number 28 x c2(W): sigma-part 28 eta_W must fit in 16S + 27E -> eta_W = 0: excluded")
print("(1) short-root SU(2): commutant contains SU(2)_l x F4 (not F4 alone); long-root: commutant E7")
# FMW SU(n) base part: omega = -(n^3 - n)/24 c1^2 + (lambda^2 - 1/4) n/2 eta.(eta - n c1)
c1sq = dot(c1, c1); chiB = 4
omega1 = -F(3 ** 3 - 3, 24) * c1sq + (F(9, 4) - F(1, 4)) * F(3, 2) * dot((8, 9), (8 - 6, 9 - 9))
fibre_room = chiB + 11 * c1sq - omega1
print("(1) visible bundle: c2 = eta sigma + omega with omega = %s; c2(TX) fibre part c2(B) + 11 c1^2 = %d; room for hidden + five-branes: sigma 16S + 27E, fibre %s" % (omega1, chiB + 11 * c1sq, fibre_room))
# constructible alternative: SU(2) spectral cover W (FMW n = 2) embedded through the short-root SU(2) of G2 (index 3);
# commutant in E8 is F4 x SU(2) (E8 > SU(2) x E7, E7 > SU(2)_(index 3) x F4), so F4 (Fibonacci at level 1) survives.
hid = []
for a in range(0, 25):
    for b in range(0, 37):
        etaW = (a, b); r2 = (a - 4, b - 6)  # eta_W - 2 c1
        if r2[0] < 0 or r2[1] < 0 or b < a:
            continue
        if (a - 2) % 2 or (b - 3) % 2:  # n even with c1 not even: lambda in Z + 1/2 and eta = c1 mod 2
            continue
        W5 = (24 - 8 - 3 * a, 36 - 9 - 3 * b)  # five-brane base class 12 c1 - eta1 - 3 eta_W
        if W5[0] < 0 or W5[1] < 0:
            continue
        I2 = dot(etaW, r2)
        for lam in (F(1, 2), F(3, 2)):
            omegaW = -F(2 ** 3 - 2, 24) * c1sq + (lam * lam - F(1, 4)) * 1 * I2
            fib = fibre_room - 3 * omegaW
            if fib >= 0:
                hid.append(dict(etaW=f"{a}S+{b}E", lam=str(lam), five_brane_base=f"{W5[0]}S+{W5[1]}E", five_brane_fibres=str(fib), omegaW=str(omegaW)))
for h_ in hid:
    print("(1) hidden SU(2) (short-root of G2, index 3):", h_)
assert hid
out["hidden_constructions"] = hid
out["hidden"] = dict(principal_index=str(principal), short_index=str(short), omega1=str(omega1), fibre_room=str(fibre_room), sigma_room="16S+27E")

# ---------------- (2) Z3-torsion locus ----------------
C = (6, 9)  # a3 in H0(3 c1): fibres over a3 = 0
gC = 1 + (dot(C, C) + dot(KB, C)) // 2
n = dot(C, C)
N = 3
adj = gC; fund = 16 * (1 - gC) + (8 - N) * n; anti = n + 2 - 2 * gC
print("(2) discriminant locus a3 = 0: curve class 3c1, self-intersection %d, genus %d; Kodaira type IV (split) -> SU(3)" % (n, gC))
print("(2) SU(3) on it: %d adjoints, fundamentals %d + antisymmetric (= anti-fundamentals) %d -> total fundamental matter %d" % (adj, fund, anti, fund + anti))
assert fund + anti == 0  # SU(3)/Z3: Z3 Mordell-Weil torsion forbids fundamentals
T = 1  # h11(F1) - 1
V = 8
charged = adj * (8 - 2)  # adjoint hypers minus their Cartan (neutral) parts
H0 = 273 - 29 * T + V - charged
h21 = H0 - 1
h11 = 2 + 1 + 2  # h11(B) + zero section + rank
weier = h0(2, 3) + h0(6, 9) - 1 - 6  # a1 in H0(c1), a3 in H0(3c1), minus scaling and Aut(F1)
print("(2) 6D anomaly: neutral hypers %d -> (h11, h21) = (%d, %d); Weierstrass (a1, a3) moduli %d + Cartan parts of %d adjoints %d = %d" % (H0, h11, h21, weier, adj, 2 * adj, weier + 2 * adj))
assert weier + 2 * adj == h21
jzero = h0(6, 9) - 1 - 6
print("(2) hexagonal (j = 0) sublocus a1 = 0: %d Weierstrass moduli" % jzero)
out["torsion"] = dict(curve_genus=gC, self_int=n, adjoints=adj, fundamentals=fund + anti, h11=h11, h21=h21, weierstrass=weier, j0_moduli=jzero)

# ---------------- (3) spectral cover ----------------
eta = (8, 9)
nef = eta[1] >= eta[0] >= 0  # on F1: aS + bE nef iff b >= a >= 0 (nef = base-point free on Hirzebruch surfaces)
rem = (eta[0] - 6, eta[1] - 9)
print("(3) eta = 8S + 9E nef/base-point free: %s; eta - 3c1 = %dS + %dE effective: %s -> irreducible covers exist (DLOW criterion); stability for fibre-dominant Kahler class (FMW)" % (nef, rem[0], rem[1], rem[0] >= 0 and rem[1] >= 0))
print("(3) but the matter curve class eta - 3c1 = 2S: S is the rigid (-1)-curve, so the curve is 2S (non-reduced, on S = P1)")
out["cover"] = dict(nef=nef, matter_curve="2S", rigid=True)

# ---------------- (4) three families on P1: texture ----------------
# zero modes on S = P1: the index lambda eta.(eta - 3c1) = 3 = h0(P1, O(2)): spin-1 of the P1 isometry SU(2)
# exact statement: with a rotation-symmetric Higgs profile the U(1) of P1 (family charges 0, 1, 2) forbids all but Y_00:
# rank 1, one heavy family. In general Y_ij = N_i N_j mu_{i+j} (Hankel in the Higgs moments mu_m = <z^m>),
# N = (1, sqrt2, 1) from the O(2) normalisation. A circular Gaussian about z0 has mu_m = z0^m: still rank 1.
Nn = np.array([1, math.sqrt(2), 1])
def hankel(mu):
    return np.array([[Nn[i] * Nn[j] * mu[i + j] for j in range(3)] for i in range(3)])
circ = hankel([0.7 ** m for m in range(5)])
print("(4) circular Higgs profile: singular values", np.round(np.linalg.svd(circ, compute_uv=False), 12), "-> rank 1 (one heavy family)")
# pole-localised Higgs with anisotropy rho = <xi^2>: mu = (1, 0, rho, 0, 3 rho^2) -> masses ~ 1, 2 rho, 2 rho^2
from scipy.optimize import brentq
def steps_pole(rho):
    sv = np.linalg.svd(hankel([1, 0, rho, 0, 3 * rho ** 2]), compute_uv=False)
    return math.log(sv[0] / sv[1]), math.log(sv[1] / sv[2])
rho = brentq(lambda r: steps_pole(r)[0] - 6.269, 1e-8, 0.1)
st = steps_pole(rho)
print("(4) Higgs at the pole with anisotropy rho = %.3e (fixed by step1 = 6.269): step2 = %.3f, ratio %.4f vs measured 0.973 +- 0.007 (%.0f sigma)" % (rho, st[1], st[1] / st[0], abs(st[1] / st[0] - 0.973) / 0.007))
out["texture"] = dict(circular_rank1=True, pole_rho=rho, pole_ratio=st[1] / st[0], pole_sigma=abs(st[1] / st[0] - 0.973) / 0.007)

# ---------------- (5) seven-strand two-photon register: rates ----------------
rows5 = []
pair_rate, eta_det, per_setting = 1e6, 0.5, 1e4
for c in range(0, 5):
    rate = pair_rate * eta_det ** 2 * (1 / 9) ** c
    rows5.append(dict(crossing=c, rate_per_s=rate, seconds_per_setting=per_setting / rate))
    print("(5) crossing gates %d: detected rate %.2e /s -> %.2e s per setting (1e4 events)" % (c, rate, per_setting / rate))
out["two_photon_rates"] = rows5

json.dump(out, open("data/toe_pass13081.json", "w"), indent=1, default=str)
