r"""Pass 12813d -- a no-go for k_Y = 4/3 with renormalisable charged-lepton masses in heterotic Z3 orbifolds.

(1) Cauchy-Schwarz.  Hypercharge is a vector Y in the 16-dimensional charge space, k_Y = 2|Y|^2.  A massless state with
    weight w and hypercharge y = Y.w obeys k_Y >= 2 y^2/|w|^2.  In Z3 orbifolds |w|^2 = 2 (untwisted), 4/3 (twisted,
    no oscillator) or 2/3 (twisted with oscillator).  For e^c (y = 1): k_Y >= 1, 3/2, 3.  Hence k_Y < 3/2 forces EVERY
    right-handed charged lepton into the untwisted sector.  (Checked below on explicit spectra: the norms are exact.)
(2) Selection rules.  Left-chiral twisted states of Z3 all come from the theta sector T1; a renormalisable coupling needs
    total twist 0 mod 3, so the allowed cubic couplings are UUU and T1T1T1.  An untwisted e^c can therefore only couple
    through UUU, with L and H untwisted too, and UUU couplings are epsilon^{ijk} in the plane index (the untwisted family
    index).  With one Higgs the lepton mass matrix is antisymmetric: spectrum (0, m, m).
Conclusion: k_Y = 4/3 in a Z3 orbifold gives m_e = 0 and m_mu = m_tau at the renormalisable level -- excluded unless
non-renormalisable operators dominate the lepton masses.  Orbifolds with order > 3 (e.g. Z6-II) evade (2).
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import explore_pass12813_z3orbifold as orb

V = np.zeros(16); V[:3] = [1 / 3, 1 / 3, -2 / 3]; z = np.zeros(16)
g, untw, tw = orb.spectrum(V, (z, z, z))
norms = dict(untwisted=sorted({round(float(w @ w), 9) for w in untw}),
             twisted_N0=sorted({round(float(w @ w), 9) for n in tw for w in tw[n][0]}),
             twisted_osc=sorted({round(float(w @ w), 9) for n in tw for w in tw[n][1]}))
bounds = {k: 2 * 1.0 / v[0] for k, v in norms.items()}
# epsilon Yukawa with Higgs in plane 3
M = np.zeros((3, 3)); M[0, 1], M[1, 0] = 1, -1
sv = np.linalg.svd(M, compute_uv=False)
out = dict(weight_norms=norms, kY_lower_bound_if_ec_in_sector=bounds, epsilon_mass_singular_values=sv.tolist(),
           conclusion="k_Y < 3/2 => all e^c untwisted => renormalisable lepton masses epsilon-antisymmetric: (0, m, m)")
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12813_kY_nogo.json"), "w"), indent=1)
