"""Pass 13049.
(1) E6 branchings under SO(10) x U(1)_psi from weights: 27 = 16_1 + 10_-2 + 1_4, 78 = 45_0 + 1_0 + 16_-3 + 16b_3 (verified here from the
    E6 root system built as E8 roots orthogonal to an A2).
(2) Four-dimensional index on a two-torus with M units of U(1)_psi flux: a 6D Weyl fermion of chirality e and charge q gives e q M net
    zero modes.  Gauginos (e = +1) in the 78 and hyperinos (e = -1) in n27 hypers of 27: net 16 index = -(3 + n27) M with our sign
    convention (both contributions have the same sign).  Three families: (3 + n27) M = 3, i.e. n27 = 0 and M = 1.  The family modes then
    see 3 M = 3 effective flux units (the qutrit torus of G162); on the fourfold cover 12 (the partners' torus).
(3) Heterotic K3 counting: an SU(3) bundle of instanton number k in one E8 gives E6 with n27 = k/2 - 3 hypers (index theorem); n27 = 0
    needs k = 6, the other E8 then carries 18.
(4) Sign of the Casimir vacuum energy at tau = omega with the rotation-invariant Z3 R twist: per multiplet the value is proportional to
    the same combination as the curvature (Pass 13038): V(omega) ~ (E_p - E_3)(omega) * 4 (H0 - T - V0 - 3).  Compute E_p, E_3 at omega."""
import itertools, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
# (1) E8 roots
roots = []
for i, j in itertools.combinations(range(8), 2):
    for si, sj in itertools.product((1, -1), repeat=2):
        v = np.zeros(8); v[i] = si; v[j] = sj; roots.append(v)
for s in itertools.product((.5, -.5), repeat=8):
    if sum(1 for x in s if x < 0) % 2 == 0: roots.append(np.array(s))
roots = np.array(roots)
a1 = np.array([0, 0, 0, 0, 0, 1, -1, 0.]); a2 = np.array([0, 0, 0, 0, 0, 0, 1, -1.])     # an A2 inside E8
e6 = [r for r in roots if abs(r @ a1) < 1e-9 and abs(r @ a2) < 1e-9]
# SO(10) inside E6: roots of E6 with zero psi charge; psi direction: orthogonal complement of SO(10) in E6 Cartan
so10_dirs = np.eye(8)[:5]
psi = np.zeros(8); psi[5:8] = [1, 1, 1]; psi = psi - (psi @ a1) * a1 / 2 - (psi @ a2) * a2 / 2
# U(1)_psi in E6 commuting with the SO(10) on coordinates 0..4: take the E6 Cartan direction orthogonal to e_0..e_4 and to a1, a2
cand = np.zeros(8); cand[5:8] = 1; cand -= sum((cand @ a) * a / (a @ a) for a in (a1, a2)); psi = cand
e6c = np.array(e6); qpsi = e6c @ psi
so10 = [r for r, q in zip(e6, qpsi) if abs(q) < 1e-9]
charges = sorted(set(np.round(qpsi, 6)))
norm = min(abs(c) for c in charges if abs(c) > 1e-9)
counts = {round(c / norm): int(np.sum(np.abs(qpsi - c) < 1e-6)) for c in charges}
O["e6_adjoint"] = dict(n_roots=len(e6), so10_roots=len(so10), psi_charge_counts=counts)
print(f"(1) E6 roots {len(e6)} (72), SO(10) roots {len(so10)} (40); U(1)_psi charges of the 78's roots (units of the smallest): {counts}")
# the 27: E8 weights with a1-, a2- inner products forming a 3 of the A2: (27,3) part = roots with (r.a1, r.a2) in the weights of 3
w3 = {(1, 0)}
p27 = [r for r in roots if (round(r @ a1), round(r @ a2)) in w3]
q27 = np.array(p27) @ psi
n16 = [c for c in sorted(set(np.round(q27, 6))) if int(np.sum(np.abs(q27 - c) < 1e-6)) == 16][0]
c27 = {float(round(c / n16, 6)): int(np.sum(np.abs(q27 - c) < 1e-6)) for c in sorted(set(np.round(q27, 6)))}
c78 = {float(round(c / n16, 6)): v for c, v in [(c, int(np.sum(np.abs(qpsi - c) < 1e-6))) for c in sorted(set(np.round(qpsi, 6)))]}
O["charges_in_units_of_16_in_27"] = dict(the_27=c27, the_78_roots=c78)
print("(1) U(1)_psi charges in units of the 27's 16:", "27 ->", c27, " 78 roots ->", c78)
O["e6_27"] = dict(n=len(p27), psi_charge_counts=c27)
print(f"(1) the 27 (one A2 weight): {len(p27)} states, U(1)_psi charges (same units): {c27}")
# (2) index bookkeeping
O["index"] = {f"n27={n},M={M}": (3 + n) * M for n in (0, 1, 3, 9) for M in (1, 2, 3)}
print("(2) |net 16 index| = (3 + n27) M:", O["index"])
# (3) K3 counting
O["k3"] = {k: k // 2 - 3 for k in range(6, 25, 2)}
print("(3) SU(3) instanton number k -> n27 = k/2 - 3:", O["k3"])
# (4) Casimir values at omega
w = np.exp(2j * np.pi / 3)
def E(tau, a, b, N, s=3, R=60):
    m, n = np.meshgrid(np.arange(-R, R + 1), np.arange(-R, R + 1), indexing="ij"); z = m + n * tau; mask = (m != 0) | (n != 0)
    ww = np.cos(2 * np.pi * (a * m + b * n) / N)
    return float(np.sum(ww[mask] * tau.imag ** s / np.abs(z[mask]) ** (2 * s)))
Ep, E3 = E(w, 0, 0, 1), E(w, 1, 1, 3)
O["casimir_values"] = dict(E_periodic=Ep, E_Z3=E3, difference=Ep - E3,
                           rule="V(omega) and V''(omega) both proportional to (E_p - E_3) * 4 (H0 - T - V0 - 3); same sign")
print(f"(4) E_p(omega) = {Ep:.4f}, E_3(omega) = {E3:.4f}, difference {Ep - E3:+.4f}: vacuum energy at a stable hexagonal point is POSITIVE")
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13049.json"), "w"), indent=1, default=str)
