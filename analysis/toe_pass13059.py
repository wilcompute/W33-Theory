"""Pass 13059 (analytic parts).
(2) Discrete anomalies of Z12 = Z4 x Z3 acting on the ALP field Phi (charge 1) and on lepton-doublet partners through Phi Delta Delta-bar
    (chiral difference +-1 per pair; each (1,2,2) pair holds two SU(2)_L doublets).  Ibanez-Ross: Z_N - G^2 needs sum_Weyl q 2T(R) = 0 mod N
    for odd N and sum q T(R) = 0 mod N/2 for even N.  Complete SO(10) multiplets (families, Higgs 16s, partner 10s and 45s) contribute
    equally to SU(3) and SU(2), so only the Delta-only coupling is non-universal.  Enumerate the number k of chiral Delta pairs and signs
    that cancel both Z4 and Z3 for SU(2) with SU(3) untouched (N_QCD = 0 keeps the ALP non-QCD).  Check the E6 contents of Pass 13044 for
    enough 10s.
(3) Radiatively induced breaking cascade.  Stage n+1 vev from a one-loop tadpole: v_{n+1} = c (g^2/16 pi^2) (M_X^2 / m_{n+1}^2) v_n
    (gauge loop with one insertion of v_n); the ratio alpha/4pi needs c M_X^2 / m^2 = 1.  Tabulate the implied step for
    M_X/m in {0.5, 1, 2} against the fitted 6.269 +- 0.025.
(4) Dynamical two-field gravity: count radiative degrees of freedom; scalar dipole radiation versus the binary-pulsar bound.
(5) Thermalisation of the ALP radial mode through Delta loops (Delta heavier than T): Gamma ~ b alpha_2^2 T^3 / S^2, compare with H at
    S = f = 1.87e8 GeV; required b."""
import json, math, os
from itertools import product
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
# (2)
sols = []
for k in range(1, 9):
    for signs in product((1, -1), repeat=k):
        s = 2 * sum(signs)            # sum over Weyl doublets of q (two doublets per pair, chiral difference +-1)
        ok4 = (s / 2) % 2 == 0          # sum q T = s/2 must vanish mod N/2 = 2
        ok3 = s % 3 == 0                # odd N: sum q 2T = s must vanish mod 3
        if ok4 and ok3 and sum(signs) != 0: sols.append((k, signs)); break   # sum(signs) != 0 keeps the hypercharge anomaly E_Y (the ALP must couple to hypercharge)
    if any(x[0] == k for x in sols): pass
kmin = min(x[0] for x in sols)
O["anomaly"] = dict(min_pairs=kmin, first_solutions=[(k, list(sg)) for k, sg in sols[:4]],
                    E6_contents_with_enough_10s={"(3,3)": 3, "(6,2)": 6, "(8,1)": 8, "(9,0)": 9})
print(f"(2) Z12-SU(2)^2 cancels with nonzero hypercharge anomaly for k = {kmin} chiral Delta pairs:", [(k, sg) for k, sg in sols[:2]], "(opposite signs cancel E_Y too)")
print("    E6 contents (Pass 13044) with >= 6 tens: (6,2) [H0 = 4: shape rule marginal], (8,1) [H0 = 28], (9,0) [H0 = 79]")
# (3)
st = 6.269
cas = {}
for r in (0.5, 0.75, 1.0, 1.5, 2.0):
    a = 1 / 42.0; ratio = (a / (4 * math.pi)) * r * r; cas[str(r)] = dict(step=-math.log(ratio), pull=(-math.log(ratio) - st) / 0.025)
O["cascade"] = cas; O["cascade_note"] = "alpha_F was fitted from step1 (circular); the content is the requirement M_X = m, automatic in a supersymmetric Higgs mechanism (the physical scalar lies in the massive vector multiplet)"
print("(3) induced-vev cascade, step = -ln[(alpha/4pi)(M_X/m)^2]:", {k: (round(v['step'], 3), round(v['pull'], 1)) for k, v in cas.items()})
# (4)
O["gravity_dynamics"] = dict(two_scalars_radiative_dof=2, GR_radiative_dof=2, scalar_modes_in_GR=0,
                             note="two scalar fields radiate scalar (monopole/dipole) waves; GR has only the two tensor modes. Binary pulsars bound dipole "
                                  "radiation to below ~1e-3 of quadrupole, so the dynamical theory needs the traceless spatial tensor, not two scalars.")
print("(4) two static scalars reproduce beta = gamma = 1 but radiate scalar modes; dynamical gravity needs the 2 tensor polarisations")
# (5)
f = 1.87e8; a2 = 1 / 30.
Hc = lambda T: 1.66 * math.sqrt(106.75) * T * T / 1.2209e19
therm = {}
for T in (3e5, 1e6, 1e7, 1e8):
    G_over_bH = a2 ** 2 * T ** 3 / f ** 2 / Hc(T); therm[f"{T:.0e}"] = dict(Gamma_over_H_per_b=G_over_bH, b_needed=1 / G_over_bH)
O["thermalisation"] = therm
print("(5) Gamma/H = b * X with X:", {k: f"{v['Gamma_over_H_per_b']:.1e} (b >= {v['b_needed']:.1e})" for k, v in therm.items()})
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13059.json"), "w"), indent=1, default=str)
