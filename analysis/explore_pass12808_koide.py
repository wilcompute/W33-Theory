r"""Pass 12808 (3): the charged-lepton masses as a Z3-circulant (residual Z3 of the geometric S3 family symmetry).
sqrt(m_k) = eigenvalues of M = a 1 + b C + conj(b) C^2 (C = cyclic shift): lambda_k = a + 2|b| cos(phi + 2 pi k/3).
Koide Q = sum m / (sum sqrt m)^2 = 1/3 + (2/3)|b|^2/a^2, so Q = 2/3  <=>  |b| = a/sqrt(2)  (equal norm in the Z3 singlet and doublet).
S3-symmetric limit (phi = 0 with real b) gives a degenerate light pair; the observed spectrum needs phi != 0 (Z3 phase).
Fit a, |b|, phi to PDG masses; report Q and the phase (Brannen's delta, ~2/9).
usage: py -3 analysis/explore_pass12808_koide.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
m = np.array([0.51099895, 105.6583755, 1776.93])            # MeV (PDG 2024 tau mass 1776.93 +- 0.09)
s = np.sqrt(m); Q = m.sum() / s.sum() ** 2
a = s.sum() / 3
# Fourier components: b = (1/3) sum_k s_k e^{-2 pi i k/3} with ordering chosen to match lambda_k = a + 2|b| cos(phi + 2 pi k/3)
best = None
for perm in [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]:
    sp = s[list(perm)]; b = sum(sp[k] * np.exp(-2j * np.pi * k / 3) for k in range(3)) / 3
    phi = np.angle(b); rec = a + 2 * abs(b) * np.cos(phi + 2 * np.pi * np.arange(3) / 3)
    if np.allclose(rec, sp, rtol=1e-9) and (best is None or abs(phi) < abs(best[2])): best = (perm, abs(b), phi)
perm, bm, phi = best
delta = (phi % (2 * np.pi / 3))
out = dict(masses_MeV=m.tolist(), Q=float(Q), Q_minus_2over3=float(Q - 2 / 3), a=float(a), abs_b=float(bm), ratio_b_over_a=float(bm / a), one_over_sqrt2=float(1 / np.sqrt(2)),
           phase_phi=float(phi), phase_mod_2pi_over_3=float(delta), brannen_2_over_9=2 / 9)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12808_koide.json"), "w"), indent=1)
print("Q = %.7f  (2/3 = 0.6666667, diff %.1e);  |b|/a = %.6f (1/sqrt2 = %.6f);  Z3 phase = %.6f rad (mod 2pi/3: %.6f; 2/9 = %.6f)" % (Q, Q - 2 / 3, bm / a, 1 / np.sqrt(2), phi, delta, 2 / 9))
