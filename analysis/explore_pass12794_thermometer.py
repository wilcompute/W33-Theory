r"""Pass 12794 (4): the code's class sum as a 'colour thermometer' built from Polyakov loops in two representations.
tr(P^2) = chi_6(P) - chi_3bar(P) (from 3 x 3 = 6 + 3bar), so the annealed class sum over a holonomy ensemble is
C_J^ann = | A0 + A1 <tr P^2> | = | 247/240 + (245/240) (6 <P_6> - 3 <P_3bar>) |, P_r = chi_r / dim r (normalised loops).
Confined (Haar): <P_6> = <P_3> = 0 -> neutral core (filtering).  Deep deconfinement: P -> 1 -> 4.0917 (no filtering).
Higher-representation loops are measured on the lattice (arXiv:2310.01940 finds fundamental and higher loops condensing at different
temperatures).  Model illustration only: Casimir scaling P_6 = P_3^(C2(6)/C2(3)) = P_3^2.5, real loops.  Exact check by Monte Carlo
over a deformed Haar ensemble (Haar x exp(h Re tr U)) that tr U^2 = chi_6 - chi_3bar and the annealed formula hold.
usage: py -3 analysis/explore_pass12794_thermometer.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
A0, A1 = 247 / 240, 245 / 240
# (a) Casimir-scaling model curve
P = np.linspace(0, 1, 101); C = np.abs(A0 + A1 * (6 * P ** 2.5 - 3 * P)); i = int(np.argmin(C))
model = dict(P3=P.tolist(), C_ann=C.tolist(), min_C=float(C[i]), at_P3=float(P[i]))
print(f"Casimir-scaling model: annealed C_J dips to {C[i]:.3f} at <P_3> = {P[i]:.2f} (neutral core {A0:.4f}, no filtering 4.0917)")
# exact caging would need 3<P_3> - 6<P_6> = A0/A1 = 1.00816; maximum of 3P - 6P^2.5:
print("max of 3P - 6P^2.5 =", float(np.max(3 * P - 6 * P ** 2.5)), "(caging needs 1.008)")
# (b) Monte Carlo check on torus-reduced Haar measure deformed by exp(h Re tr U): annealed |<A0 + A1 tr U^2>| vs formula with characters
rng = np.random.default_rng(3); rows = []
th = rng.uniform(0, 2 * np.pi, (400000, 2)); ph = np.c_[th, -th.sum(1)]; d = np.exp(1j * ph)
vdm = np.abs((d[:, 0] - d[:, 1]) * (d[:, 0] - d[:, 2]) * (d[:, 1] - d[:, 2])) ** 2          # Haar density on the torus
tr1 = d.sum(1); tr2 = (d ** 2).sum(1); chi6 = 0.5 * (tr1 ** 2 + tr2); chi3b = np.conj(tr1)
for h in (0.0, 0.5, 1.0, 2.0, 4.0):
    w = vdm * np.exp(h * tr1.real); w /= w.sum()
    P3 = float((w * tr1).sum().real / 3); P6 = float((w * chi6).sum().real / 6)
    direct = float(abs(A0 + A1 * (w * tr2).sum())); formula = float(abs(A0 + A1 * (6 * P6 - 3 * P3)))
    rows.append(dict(h=h, P3=P3, P6=P6, C_ann_direct=direct, C_ann_formula=formula))
    print(f"h={h}: <P3>={P3:.3f} <P6>={P6:.3f}  C_ann direct {direct:.4f}  via characters {formula:.4f}")
json.dump(dict(model=model, deformed_haar=rows, formula="C_ann = |247/240 + (245/240)(6<P_6> - 3<P_3bar>)|"),
          open(os.path.join(ROOT, "data", "explore_pass12794_thermometer.json"), "w"), indent=1)
