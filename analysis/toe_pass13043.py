"""Pass 13043.
(1) Self term of an exchange mass.  Partners on the cover C/(2 Lambda) (Lambda hexagonal, unit minimal length), families on C/Lambda.  A
    mass induced by a bulk mediator of mass mu with propagator g(r) = K0(mu r) (two transverse dimensions), with the local (zero-winding)
    term absent, gives M = sum_t c_t T_t, c_t = sum_{w in t + 2 Lambda, w != 0} g(|w|).  Eigenvalues c0 + 3c (trivial character) and c0 - c
    (others).  Self-term ratio eps = c0 / c must satisfy the fitted (3 + eps)/(1 - eps) = 3.007 +- 0.023, i.e. eps = 0.0017 +- 0.0057.
    Find the minimal mu.
(2) Internal sign flip: Weyl group of D5 (permutations with an even number of sign changes) acting on the Cartan coordinates.  Is there an
    element with B-L -> -(B-L), T3R -> T3R, T3L -> T3L?  And with B-L -> -(B-L), T3R -> -T3R, T3L -> -T3L (charge conjugation on the Cartan)?
(3) Z2 roles and the 6D Green-Schwarz scan.  The couplings need: Sigma_a (45, even, constant, mass arrow), Sigma_b (45, odd, odd profile,
    D coupling), a Delta-only vacuum (a 45 along T3R, or 54 + singlet), X (10), X~ (45), psi, phi, phibar (16).  Scan contents with
    n10 >= 1, n16 >= 3 and either n45 >= 4 or (n45 >= 3 and n54 >= 1)."""
import itertools, json, math, os
import numpy as np
from scipy.special import k0
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
w = np.exp(2j * np.pi / 3)
def csum(t, mu, R=30):
    m, n = np.meshgrid(np.arange(-R, R + 1), np.arange(-R, R + 1), indexing="ij")
    z = (t[0] + 2 * m) + (t[1] + 2 * n) * w; r = np.abs(z); mask = r > 1e-12
    return float(np.sum(k0(mu * r[mask])))
rows = []
for mu in [1, 2, 3, 4, 5, 6, 7, 8, 10, 12]:
    c0 = csum((0, 0), mu); cs = [csum(t, mu) for t in [(1, 0), (0, 1), (1, 1)]]
    eps = c0 / cs[0]; ratio = (3 + eps) / (1 - eps)
    rows.append(dict(mu=mu, c0=c0, c=cs, equal_weights=max(cs) / min(cs) - 1, eps=eps, ratio=ratio))
    print(f"(1) mu={mu:2d}: c(t) equal to {max(cs)/min(cs)-1:.1e}; eps = c0/c = {eps:.2e}; predicted factor {ratio:.4f}")
ok = [r["mu"] for r in rows if abs(r["eps"] - 0.0017) < 0.0057]
O["self_term"] = dict(rows=rows, mu_allowed=ok, note="mu in units of the inverse minimal lattice length of the families' torus; local term assumed absent")
print("(1) mu values compatible with eps = 0.0017 +- 0.0057:", ok)
# (2) Weyl group search
BL = np.array([2 / 3, 2 / 3, 2 / 3, 0, 0]); T3R = np.array([0, 0, 0, .5, .5]); T3L = np.array([0, 0, 0, .5, -.5])
found_keep, found_C = [], []
for perm in itertools.permutations(range(5)):
    for signs in itertools.product((1, -1), repeat=5):
        if np.prod(signs) < 0: continue
        Wm = np.zeros((5, 5))
        for i, p in enumerate(perm): Wm[p, i] = signs[i]
        if np.allclose(Wm @ BL, -BL) and np.allclose(Wm @ T3R, T3R) and np.allclose(Wm @ T3L, T3L): found_keep.append((perm, signs))
        if np.allclose(Wm @ BL, -BL) and np.allclose(Wm @ T3R, -T3R) and np.allclose(Wm @ T3L, -T3L): found_C.append((perm, signs))
O["weyl"] = dict(flip_BL_keep_SU2s=len(found_keep), flip_all_three=len(found_C))
print(f"(2) W(D5) elements with B-L -> -(B-L) and T3L, T3R fixed: {len(found_keep)};  with all three flipped: {len(found_C)}")
# what an inner element flipping B-L must do to the SU(2) Cartans
others = set()
for perm in itertools.permutations(range(5)):
    for signs in itertools.product((1, -1), repeat=5):
        if np.prod(signs) < 0: continue
        Wm = np.zeros((5, 5))
        for i, p in enumerate(perm): Wm[p, i] = signs[i]
        if np.allclose(Wm @ BL, -BL):
            others.add((tuple(np.round(Wm @ T3R, 3)), tuple(np.round(Wm @ T3L, 3))))
O["weyl"]["images_of_T3R_T3L_when_BL_flips"] = [str(o) for o in sorted(others)]
print("(2) when B-L flips, (T3R, T3L) go to:", sorted(others))
# (3) Green-Schwarz scan with role filters (coefficients from Pass 13040)
coef = {"10": (1, 1, 0), "16": (2, -1, .75), "45": (8, 2, 3), "54": (12, 18, 3)}   # (A, B, C)
lam = 2; sols = []
for n10, n16, n45, n54 in itertools.product(range(1, 13), range(3, 15), range(3, 7), range(0, 3)):
    if not (n45 >= 4 or (n45 >= 3 and n54 >= 1)): continue
    n = {"10": n10, "16": n16, "45": n45, "54": n54}
    if abs(coef["45"][1] - sum(n[r] * coef[r][1] for r in n)) > 1e-9: continue
    ab = lam / 6 * (coef["45"][0] - sum(n[r] * coef[r][0] for r in n)); bb = lam ** 2 / 3 * (sum(n[r] * coef[r][2] for r in n) - coef["45"][2])
    found = []
    for b1 in range(-20, 21):
        for b2 in range(-20, 21):
            if abs(-2 * b1 - 2 * b2 - ab) < 1e-9 and abs(2 * b1 * b2 - bb) < 1e-9: found.append(("U", b1, b2))
            if abs(3 * b1 - b2 - ab) < 1e-9 and abs(b1 * b1 - b2 * b2 - bb) < 1e-9: found.append(("odd", b1, b2))
    H = 10 * n10 + 16 * n16 + 45 * n45 + 54 * n54; H0 = 273 - 29 + 45 - H
    if found and H0 >= 0: sols.append(dict(n10=n10, n16=n16, n45=n45, n54=n54, a_dot_b=ab, b_dot_b=bb, b=found[:2], H0=H0))
O["gs_role_scan"] = sols
print(f"(3) contents with the needed roles passing Green-Schwarz (T=1, H0 >= 0): {len(sols)}")
for s in sols[:15]: print("    ", s)
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13043.json"), "w"), indent=1, default=str)
