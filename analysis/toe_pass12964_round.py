"""Pass 12964 (Claude track).
(1) Abelian (Cartan) flux cannot break SU(5) -> SM with massless hypercharge in E6 (flag route of 5ee4dc8e4 / Pass 12963).
    Tree-level Stueckelberg: a U(1) generator X carrying internal flux c1 mixes with the B-axions b_k (H = dB - omega_YM gives
    (d b_k - c_k A_X)^2 with c_k the H^2 components of c1); the massless combinations are orthogonal (trace form) to every flux
    generator.  SM-commuting Cartan generators of E6 = span(Y, chi, psi); chi, psi are constant on SU(5) multiplets.  So
    X _|_ Y  =>  X in span(chi, psi)  =>  SU(5) unbroken.  Verified on the explicit 27 (standard E6 Z' charges).
(2) Consequently the 12963 index result (three families iff flux _|_ a root) applies to fluxes in span(chi, psi) - which leave
    SU(5) intact: the flag route needs a NON-ABELIAN homogeneous bundle (as the CY constructions of arXiv:1411.0034) or an
    extra mechanism (4D Higgs) to reach the SM.
(3) Low-energy content of a flux in span(chi, psi) with root-orthogonal mu: three complete 27s (E6SSM-like: 3 x (Q,u,d,L,e,N,
    D,Dc,Hu,Hd,S)); complete SU(5) multiplets leave the closure's alpha_1 mismatch unchanged (Pass 12962).
(4) Belle II evidence-row recipe: given an observed 90% CL upper limit on BR(B -> baryon + invisible), B' keeps the fraction of its
    required-BR distribution (Pass 12911 prior) below the limit: factor = 1 - cov(limit)."""
import json, math, os
from fractions import Fraction as F
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
# 27 of E6 as SU(5) x U(1)chi x U(1)psi (chi, psi unnormalised), with SM hypercharge per component and multiplicity
comps = [  # name, SU(5) multiplet, mult, Y, chi, psi
    ("Q", "10", 6, F(1, 6), -1, 1), ("u^c", "10", 3, F(-2, 3), -1, 1), ("e^c", "10", 1, F(1), -1, 1),
    ("d^c", "5bar16", 3, F(1, 3), 3, 1), ("L", "5bar16", 2, F(-1, 2), 3, 1), ("N", "1_16", 1, F(0), -5, 1),
    ("D", "5_10", 3, F(-1, 3), 2, -2), ("H_u", "5_10", 2, F(1, 2), 2, -2),
    ("D^c", "5bar10", 3, F(1, 3), -2, -2), ("H_d", "5bar10", 2, F(-1, 2), -2, -2), ("S", "1_1", 1, F(0), 0, 4)]
assert sum(c[2] for c in comps) == 27
tr = lambda i, j: sum(c[2] * F(c[i]) * F(c[j]) for c in comps)
res["traces_over_27"] = {"tr(Y chi)": str(tr(3, 4)), "tr(Y psi)": str(tr(3, 5)), "tr(chi psi)": str(tr(4, 5)),
                         "tr(Y Y)": str(tr(3, 3)), "tr(Y)": str(sum(c[2] * c[3] for c in comps))}
assert tr(3, 4) == 0 and tr(3, 5) == 0 and tr(4, 5) == 0
# chi, psi constant on each SU(5) multiplet; Y not
mult = {}
for c in comps:
    mult.setdefault(c[1], set()).add((c[4], c[5]))
res["chi_psi_constant_on_SU5_multiplets"] = all(len(v) == 1 for v in mult.values())
Ys = {}
for c in comps:
    Ys.setdefault(c[1], set()).add(c[3])
res["Y_varies_inside_SU5_multiplets"] = any(len(v) > 1 for v in Ys.values())
assert res["chi_psi_constant_on_SU5_multiplets"] and res["Y_varies_inside_SU5_multiplets"]
res["lemma"] = ("flux generator X = aY + b chi + c psi; massless Y requires tr(XY) = a tr(Y^2) = 0 => a = 0 => X constant on SU(5) "
                "multiplets => SU(5) unbroken. Abelian Cartan flux + massless hypercharge cannot reach the SM.")
res["low_energy_root_orthogonal_flux"] = "three complete 27s (E6SSM-like); complete SU(5) multiplets: alpha_1 mismatch unchanged"
# (4) Belle II evidence recipe with Pass 12911 prior
rng = np.random.default_rng(12911); n = 2_000_000
acp = 10 ** rng.uniform(-3, 0, n); TR = 10 ** rng.uniform(math.log10(6), math.log10(17), n); r = 10 ** rng.uniform(-1, 0, n)
BRneed = 1.3e-8 / (acp * TR / 60 * r); allowed = BRneed <= 1e-5
factor = lambda lim: float(np.mean(BRneed[allowed] < lim))
res["belle_evidence_factor"] = {f"{lim:.0e}": factor(lim) for lim in (1e-5, 3e-6, 1e-6, 3e-7, 1e-7, 3e-8)}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12964_round.json"), "w"), indent=1)
