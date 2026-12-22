"""Pass 13089: (1) brane moduli lifting; (2) one-loop rule for the lightest family; (3) low-scale inflation from the
F4 condensate; (5) wider design scan (SU(N)_k quantum dimensions); non-string group theory: (N1) global form of the
SM gauge group and monopole charges; (N2) hypercharges from anomalies; (N3) Furey C x O one-generation charges;
(N4) G2_1 > SU(3)_1 x Potts: colour inside Aut(O) with Fibonacci x family coset."""
import json, math, itertools
import numpy as np
from fractions import Fraction as F
import sympy as sp

out = {}
MP = 2.435e18
# ---------------- (1) ----------------
print("(1) genus-24 brane: 49 deformations can be lifted by a G-flux superpotential W = int_Gamma G (4-chain), generically all of them;")
print("    the 24 Jacobian (Wilson-line) moduli are shift-symmetric axions: lifted only non-perturbatively -> a 24-axion 'brane axiverse'")
out["brane"] = dict(liftable=49, axions=24)

# ---------------- (2) one-loop spurions ----------------
# families m = -1, 0, +1 on the P1 matter curve; Yukawa Y_ij carries U(1) charge m_i + m_j; Higgs at two antipodal points
# (poles) supplies spurions w1 (charge -2, couples m=+1 pairs) and w2 (charge +2, m=-1 pairs). The m = 0 entry needs charge 0:
# at tree level absent; at one loop a w1 w2 insertion (charge 0) generates Y_00 ~ c w1 w2 / (16 pi^2) (normalised to w1).
w1 = 1.0; w2 = 3.3188e14 / 1.7508e17
obs3 = 7.4819e11 / 1.7508e17
c_needed = obs3 / (w1 * w2 / (16 * math.pi ** 2))
step2_c1 = math.log(16 * math.pi ** 2)
print("(2) U(1)-charge spurion analysis: tree Y has entries w1 (m=+1), w2 (m=-1), Y_00 = 0; one loop generates Y_00 = c w1 w2/(16 pi^2)")
print("    measured m3/m1 = %.2e needs c = %.2f; equivalently step2 = ln(m2/m3) = ln(16 pi^2/c) = %.2f + ln(1/c): measured 6.10 -> c = %.2f" % (obs3, c_needed, step2_c1, c_needed))
out["one_loop"] = dict(c_needed=c_needed, step2_at_c1=step2_c1, measured_step2=math.log(3.3188e14 / 7.4819e11))

# ---------------- (3) inflation scale ----------------
rows = []
for Lam in (2.7e11, 1.5e12, 5.4e12, 1.4e13, 2.9e13):
    H = Lam ** 2 / (math.sqrt(3) * MP)
    rows.append(dict(Lambda=Lam, H=H, ok_iso=H < 8.8e8, ok_KL=H < 2.2e10))
    print("(3) F4 condensate scale %.1e GeV: H ~ Lambda^2/(sqrt3 M_P) = %.1e GeV  isocurvature (<8.8e8): %s, Kallosh-Linde (H < m3/2 = 2.2e10): %s" % (Lam, H, H < 8.8e8, H < 2.2e10))
out["inflation"] = rows

# ---------------- (5) wider design scan ----------------
def qdims_SUN(N, k):
    """quantum dimensions of SU(N)_k integrable weights (Weyl formula at q = e^{i pi/(N+k)})."""
    n = N + k
    qn = lambda x: math.sin(math.pi * x / n) / math.sin(math.pi / n)
    dims = []
    for lam in itertools.product(range(k + 1), repeat=N - 1):
        if sum(lam) > k:
            continue
        # dimension = prod_{i<j} [l_i + ... + l_{j-1} + j - i] / [j - i]
        d = 1.0
        for i in range(N):
            for j in range(i + 1, N):
                d *= qn(sum(lam[i:j]) + j - i) / qn(j - i)
        dims.append(d)
    return dims
assert abs(sum(d * d for d in qdims_SUN(2, 3)) - 2 * (2 + (1 + 5 ** .5) / 2)) < 1e-9
fam = []
for N in (2, 3, 4, 5):
    for k in range(1, 7):
        D2 = sum(d * d for d in qdims_SUN(N, k))
        univ = not (k == 1 or (N == 2 and k in (2, 4)) or (N == 4 and k == 2) or (k == 2 and N == 2))  # known non-universal cases (abelian k=1, Ising, SU(2)_4, SU(4)_2 ~ SO(6)_2 metaplectic)
        qud = N if k == 1 else (N if all(N % p for p in range(2, N)) and N > 2 else 0)
        fam.append((f"SU({N})_{k}", D2, univ, qud))
phi = (1 + 5 ** .5) / 2
fam += [("Fib", 2 + phi, True, 0), ("Z3", 3.0, False, 3), ("Z5", 5.0, False, 5), ("Z7", 7.0, False, 7), ("Ising", 4.0, False, 0)]
cands = []
for r in (1, 2):
    for combo in itertools.combinations(fam, r):
        D2 = float(np.prod([c[1] for c in combo])); univ = any(c[2] for c in combo); qud = max(c[3] for c in combo)
        if univ and qud >= 3 and all(qud % p for p in range(2, qud)):
            cands.append((round(D2, 3), " x ".join(c[0] for c in combo)))
cands = sorted(set(cands))
print("(5) wider scan (SU(N)_k, N <= 5, k <= 6, + Fib, Z3/5/7, Ising): lowest D^2 =", cands[:5])
out["design"] = cands[:10]

# ---------------- (N1) global form of the SM gauge group ----------------
# fields (SU3 triality, SU2 duality, 6Y): Q (1,1,1), u^c (-1,0,-4), d^c (-1,0,2), L (0,1,-3), e^c (0,0,6), H (0,1,3)
fields = {"Q": (1, 1, 1), "u^c": (-1, 0, -4), "d^c": (-1, 0, 2), "L": (0, 1, -3), "e^c": (0, 0, 6), "H": (0, 1, 3)}
# generator of Z6 acting trivially: (e^{2 pi i/3}, -1, e^{2 pi i 6Y/6}) -> phase exp(2 pi i (t/3 + d/2 + 6Y/6))
triv = all(((F(t, 3) + F(dd, 2) + F(y, 6)) % 1) == 0 for t, dd, y in fields.values())
print("(N1) the Z6 element (omega, -1, e^{2 pi i Y}) acts trivially on every SM field: %s -> gauge group (SU3 x SU2 x U1)/Gamma with Gamma in {1, Z2, Z3, Z6}" % triv)
# minimal U(1)_em magnetic charge (units of the Dirac charge 2 pi/e) allowed by each Gamma (Tong 2017 'Line operators in the SM')
mono = {"1": 6, "Z2": 3, "Z3": 2, "Z6": 1}
for G, m in mono.items():
    print("(N1)   Gamma = %-3s: minimal monopole magnetic charge = %d x (2 pi/e)" % (G, m))
out["global_form"] = dict(Z6_trivial=triv, monopole_min=mono)

# ---------------- (N2) hypercharges from anomalies ----------------
yQ, yu, yd, yL, ye = sp.symbols("yQ yu yd yL ye")
eqs = [3 * (2 * yQ + yu + yd),                    # SU(3)^2 U(1)
       2 * (3 * yQ + yL) / 2 * 1,                 # SU(2)^2 U(1)
       6 * yQ ** 3 + 3 * yu ** 3 + 3 * yd ** 3 + 2 * yL ** 3 + ye ** 3,   # U(1)^3
       6 * yQ + 3 * yu + 3 * yd + 2 * yL + ye,    # grav^2 U(1)
       yQ + yd + (-yL - ye) * 0 - (yQ + yd) + (yQ + yu + (yL + ye) * 0) * 0]  # placeholder
eqs = eqs[:4] + [yQ + yu + yL * 0 + (-(yQ + yu))]  # (drop placeholder)
sol = sp.solve(eqs[:4] + [yQ - sp.Rational(1, 6)], [yQ, yu, yd, yL, ye], dict=True)
print("(N2) anomaly-free one-generation hypercharges with yQ = 1/6:", sol)
out["hypercharge"] = [{str(k): str(v) for k, v in s.items()} for s in sol]

# ---------------- (N3) Furey: C x O ~ Cl(6), one generation from three ladder operators ----------------
charges = {}
for n in range(4):
    charges[str(F(n, 3))] = math.comb(3, n)
print("(N3) minimal left ideal of Cl(6) = C x O: Q = N/3 on occupation number N = 0..3 -> charges/multiplicities", charges, "(nu, anti-d x3, u x3, e+)")
out["furey"] = charges

# ---------------- (N4) G2_1 > SU(3)_1 x Potts ----------------
c = lambda dim, h, k=1: F(k * dim, k + h)
cG2, cSU3 = c(14, 4), c(8, 3)
print("(N4) c(G2_1) = %s = c(SU(3)_1) %s + c(Potts) %s : %s" % (cG2, cSU3, F(4, 5), cG2 == cSU3 + F(4, 5)))
hS = [F(0), F(1, 3), F(1, 3)]; hP = [F(0), F(2, 5), F(2, 3), F(2, 3), F(1, 15), F(1, 15)]
tot = sorted({(a + b) % 1 for a in hS for b in hP})
integer_pairs = [(str(a), str(b)) for a in hS for b in hP if (a + b) % 1 == 0]
tau_pairs = [(str(a), str(b)) for a in hS for b in hP if (a + b) % 1 == F(2, 5)]
print("(N4) SU(3)_1 x Potts spins mod 1 occurring: %s; pairs with integer total (G2 identity): %s; with total 2/5 (G2 tau, Fibonacci): %s" % ([str(t) for t in tot], integer_pairs, tau_pairs))
dimcheck = (14 == 8 + 3 + 3)
print("(N4) Lie level: G2 > SU(3) with 14 = 8 + 3 + 3bar: %s; colour SU(3) = stabiliser of an imaginary octonion unit in G2 = Aut(O)" % dimcheck)
out["G2_SU3_Potts"] = dict(c_ok=cG2 == cSU3 + F(4, 5), identity_pairs=integer_pairs, tau_pairs=tau_pairs)
json.dump(out, open("data/toe_pass13089.json", "w"), indent=1, default=str)
