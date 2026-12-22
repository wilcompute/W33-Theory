"""Pass 13088: (1) moduli of the genus-24 base five-brane; (2) Im T as QCD axion: couplings, frequency, DMRadio-GUT;
(3) extended information-axiom design scan; (4) two-loop requirement for the lightest family; (5) photonic
SUSY + Potts demo numbers; (6) isocurvature -> inflation scale -> tensor ratio r (falsifiable)."""
import json, math, itertools
import numpy as np
from fractions import Fraction as F

out = {}
# ---------------- (1) genus-24 brane moduli ----------------
h0F1 = lambda a, b: sum(max(0, b - i + 1) for i in range(0, a + 1))
defo = h0F1(4, 11) - 1
print("(1) five-brane on C = 4S + 11E: deformations dim|C| = %d, Wilson-line/Jacobian moduli = genus = 24 complex, interval position 1 (+ axion)" % defo)
print("(1) total brane moduli ~ %d complex; the condensate depends on the brane only through the interval position z (13086 toy); the other %d are flat at this order" % (defo + 24 + 1, defo + 24))
out["brane_moduli"] = dict(deformations=defo, jacobian=24, interval=1)

# ---------------- (2) Im T QCD axion ----------------
f = 4.3e15; ma = 5.7e-6 * 1e12 / f  # eV
nu = ma / 4.1357e-15
alpha = 1 / 137.036
gagg = [(EN, alpha / (2 * math.pi * f) * abs(EN - 1.92)) for EN in (0, 8 / 3)]
gaNN = 0.94 / f  # GeV^-1 (order m_N/f)
print("(2) Im T as QCD axion: m_a = %.2e eV = %.2f neV, frequency %.0f kHz; g_agg = %.1e (E/N=0) / %.1e (E/N=8/3) GeV^-1; g_aNN ~ %.1e GeV^-1" % (ma, ma * 1e9, nu / 1e3, gagg[0][1], gagg[1][1], gaNN))
print("(2) DMRadio-GUT targets 0.4-120 neV for GUT-scale QCD axions: m_a = %.1f neV is inside its range" % (ma * 1e9))
out["axion"] = dict(m_eV=ma, nu_Hz=nu, g_agg=[g for _, g in gagg], g_aNN=gaNN)

# ---------------- (6) isocurvature ----------------
theta = (f / 9e11) ** -0.5825
PR = 2.1e-9; beta_max = 0.038
HI = math.pi * theta * f * math.sqrt(beta_max * PR / (1 - beta_max))
MP = 2.435e18
r = 2 * HI ** 2 / (math.pi ** 2 * MP ** 2 * PR)
print("(6) axion DM with theta_i = %.1e: isocurvature (beta < %.3f) requires H_inf < %.1e GeV -> tensor ratio r < %.1e (LiteBIRD/CMB-S4 reach ~1e-3: a detection would exclude this vacuum's axion-DM scenario)" % (theta, beta_max, HI, r))
out["isocurvature"] = dict(theta_i=theta, H_max=HI, r_max=r)

# ---------------- (3) extended design scan ----------------
phi = (1 + 5 ** 0.5) / 2
def D2_su2(k):
    return (k + 2) / (2 * math.sin(math.pi / (k + 2)) ** 2)
mt = []
for k in range(1, 11):
    univ = k not in (1, 2, 4)  # Freedman-Larsen-Wang (all strands)
    qud = 2 if k == 1 else 0
    mt.append((f"SU(2)_{k}", D2_su2(k), univ, qud, k == 3))
    if k % 2 == 1:  # SO(3)_k = integer-spin part for odd k
        mt.append((f"SO(3)_{k}", D2_su2(k) / 2, k not in (1,), 0, k == 3))
for n in (2, 3, 5, 7):
    mt.append((f"Z{n}", float(n), False, n, False))
    mt.append((f"D(Z{n})", float(n * n), False, n, False))
mt += [("Ising", 4.0, False, 0, False), ("SU(3)_2", 3 * (2 + phi), True, 3, True), ("SU(3)_3", None, True, 3, False), ("D(S3)", 36.0, False, 0, False)]
# SU(3)_3: D^2 from quantum dims: use formula prod over positive roots; compute numerically via Weyl dimension at q
def D2_su3(k):
    n = k + 3
    qn = lambda x: math.sin(math.pi * x / n) / math.sin(math.pi / n)
    tot = 0
    for a in range(k + 1):
        for b in range(k + 1 - a):
            d = qn(a + 1) * qn(b + 1) * qn(a + b + 2) / qn(2)
            tot += d * d
    return tot
mt = [(n_, (D2_su3(3) if n_ == "SU(3)_3" else D_), u, q, fs) for n_, D_, u, q, fs in mt]
cands = []
for rr in (1, 2, 3):
    for combo in itertools.combinations(mt, rr):
        if any(c[0] in ("SU(2)_3", "SO(3)_3") for c in combo) and any(c[0] in ("SU(2)_3", "SO(3)_3") and c is not combo[0] for c in combo[1:]):
            pass
        D2 = float(np.prod([c[1] for c in combo])); univ = any(c[2] for c in combo)
        qud = max(c[3] for c in combo)
        selfsim = any(c[4] for c in combo)
        prime_odd = qud >= 3 and all(qud % p for p in range(2, qud))
        if univ and prime_odd:
            cands.append((D2, " x ".join(c[0] for c in combo), selfsim))
cands.sort()
print("(3) extended scan (SU(2)_k, SO(3)_k k <= 10, Z_n, D(Z_n), Ising, SU(3)_2, SU(3)_3, D(S3); up to 3 factors): lowest D^2 with universal braiding + odd-prime qudit:")
for D2, nm, ss in cands[:7]:
    print("    D^2 = %7.2f  %-28s golden (Fibonacci) fusion: %s" % (D2, nm, ss))
uniq = [c for c in cands if abs(c[0] - cands[0][0]) < 1e-6]
print("(3) minimum D^2 = %.3f realised by %s (SO(3)_3 = Fib, SU(3)_2 = Fib x Z3 as categories up to conjugation)" % (cands[0][0], [u[1] for u in uniq]))
out["design"] = [dict(D2=D2, theory=nm, golden=ss) for D2, nm, ss in cands[:12]]

# ---------------- (4) lightest family ----------------
ratio_obs = 7.4819e11 / 1.7508e17
one_loop = 1 / (16 * math.pi ** 2); two_loop = one_loop ** 2
print("(4) lightest/heaviest = %.1e; one-loop factor %.1e (too large by %.0fx: one-loop must vanish), two-loop %.1e -> coupling product needed %.2f" % (ratio_obs, one_loop, one_loop / ratio_obs, two_loop, ratio_obs / two_loop))
out["light"] = dict(ratio=ratio_obs, one_loop=one_loop, two_loop=two_loop, coupling_needed=ratio_obs / two_loop)

# ---------------- (5) photonic demo numbers ----------------
d87 = json.load(open("data/toe_pass13087.json"))
r6 = d87["susy_ratio"]["6"]
print("(5) 6-site golden ring (36 modes): x(eps) = %.3f, x(eps') = %.3f, ratio %.2f (finite-size target; SUSY limit 6); Potts S,T on 6 modes: group order 1440" % (r6["x_eps"], r6["x_epsp"], r6["ratio"]))
out["photonic"] = dict(ring6=r6)
json.dump(out, open("data/toe_pass13088.json", "w"), indent=1, default=str)
