r"""Pass 12809 (3): charged-fermion spectra as Z3 circulants at a common scale (M_Z), and the mixing consequences.
sqrt(m_k) = a + 2|b| cos(phi + 2 pi k/3);  Q = 1/3 + (2/3) r^2, r = |b|/a.  Running masses at M_Z (Xing, Zhang, Zhou, PRD 86, 013013 (2012) table):
  leptons e, mu, tau = 0.486570, 102.7181, 1746.17 MeV;  up u, c, t = 1.38 MeV, 0.638 GeV, 172.1 GeV;  down d, s, b = 2.82 MeV, 57 MeV, 2.86 GeV.
Mixing: if two sectors are Z3 circulants in the same basis, the Fourier matrix F diagonalises both and their mixing matrix is 1 at leading order
(CKM ~ 1); a circulant charged-lepton sector against a flavour-diagonal neutrino sector gives the trimaximal matrix F.
usage: py -3 analysis/explore_pass12809_quark_circulants.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sectors = {"leptons_MZ": [0.486570, 102.7181, 1746.17], "up_MZ": [1.38, 638.0, 172100.0], "down_MZ": [2.82, 57.0, 2860.0], "leptons_pole": [0.51099895, 105.6583755, 1776.93]}
def circ(m):
    s = np.sqrt(np.array(m)); a = s.mean(); Q = sum(m) / s.sum() ** 2; best = None
    for perm in [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]:
        sp = s[list(perm)]; b = sum(sp[k] * np.exp(-2j * np.pi * k / 3) for k in range(3)) / 3; phi = np.angle(b)
        if np.allclose(a + 2 * abs(b) * np.cos(phi + 2 * np.pi * np.arange(3) / 3), sp, rtol=1e-9) and (best is None or abs(phi % (2 * np.pi / 3)) < best[1]):
            best = (abs(b) / a, phi % (2 * np.pi / 3))
    return dict(Q=float(Q), r=float(best[0]), r2=float(best[0] ** 2), phase=float(best[1]))
res = {k: circ(v) for k, v in sectors.items()}
F = np.array([[np.exp(2j * np.pi * j * k / 3) for k in range(3)] for j in range(3)]) / np.sqrt(3)
out = dict(sectors=res, fourier_mixing_abs2=np.round(np.abs(F) ** 2, 4).tolist(), ckm_leading_order="identity (same circulant basis for up and down)")
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12809_quark_circulants.json"), "w"), indent=1)
for k, v in res.items(): print("%-13s Q = %.4f  r = |b|/a = %.4f (r^2 = %.4f)  phase = %.4f" % (k, v["Q"], v["r"], v["r2"], v["phase"]))
