r"""Pass 12863a.
(1) Generations from a Heisenberg group acting on the copy index (the W(3,3)-native option, independent of orbifold positions):
    for three copies of the 27 transforming as a Delta(27) triplet, the invariant cubic couplings are sum_a psi_a phi_a chi_a and
    sum_{a,b,c distinct} psi_a phi_b chi_c, so Y = y1 diag(v) + y2 offdiag(v_third) -- the orbifold texture with eps = y2/y1
    free.  Continuous fit to the up-quark ratios and a tuning measure (1% random perturbations of the best fit).
    Also: inside ONE 27, the diagonal translation splits 27 = 9 + 9 + 9 (3 entries per block), so one 27 cannot hold three
    complete generations.
(2) Transversal gates of the [[3,1,2]]_3 code from AME(4,3): which U^{x3} (U in the single-qutrit Clifford group generators)
    preserve the code, and their logical action.
(3) Spreads of W(3,3) (exact covers of the 40 points by 10 lines) and those invariant under the A1^2 involution of AME(4,3)."""
import json, os, itertools
import numpy as np
from scipy.optimize import minimize
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
w = np.exp(2j * np.pi / 3)
# one 27 under the diagonal translation
charges = Counter()
for X in range(3):
    for i in range(3):
        for j in range(3): charges[(X, (j - i) % 3)] += 1          # z-orbit label = j - i; 3 orbits/block, each -> charges 0,1,2
res['one_27_split_under_z'] = '27 = 9_0 + 9_1 + 9_2, each charge sector = one z-orbit per block (3 entries per block)'
def Y(v, e):
    v0, v1, v2 = v
    return np.array([[v0, e * v2, e * v1], [e * v2, v1, e * v0], [e * v1, e * v0, v2]], complex)
target = np.log10([7.4e-3, 1.25e-5])
def obj(x):
    # O(1) vevs: |v_i| in [0.3, 1] via a smooth map; eps in [1e-2, 1e2]
    r1 = 0.3 + 0.7 / (1 + np.exp(-x[0])); r2 = 0.3 + 0.7 / (1 + np.exp(-x[2]))
    v = (1, r1 * np.exp(1j * x[1]), r2 * np.exp(1j * x[3])); e = 10 ** (2 * np.tanh(x[4]))
    s = np.linalg.svd(Y(v, e), compute_uv=False); s = s / s[0]
    return float(np.sum((np.log10(np.maximum(s[1:], 1e-30)) - target) ** 2))
rng = np.random.default_rng(128631)
best = None
for _ in range(400):
    x0 = np.concatenate([rng.normal(size=4), [rng.uniform(-3, 3)]])
    r = minimize(obj, x0, method='Nelder-Mead', options=dict(maxiter=4000, xatol=1e-10, fatol=1e-14))
    if best is None or r.fun < best.fun: best = r
xb = best.x
r1 = 0.3 + 0.7 / (1 + np.exp(-xb[0])); r2 = 0.3 + 0.7 / (1 + np.exp(-xb[2]))
res['delta27_fit_O1_vevs'] = dict(residual=float(f'{best.fun:.2e}'), eps=float(f'{10 ** (2 * np.tanh(xb[4])):.4g}'),
                          v_moduli=[1, round(r1, 4), round(r2, 4)], v_phases_deg=[0, round(np.degrees(xb[1]) % 360, 3), round(np.degrees(xb[3]) % 360, 3)])
res['note_unconstrained'] = 'with unbounded vevs eps -> 0 and Y = diag(v): the hierarchy is then put in by hand'
ok = 0
for _ in range(2000):
    xp = xb + 0.01 * rng.normal(size=5)
    ok += obj(xp) < 2 * 0.3 ** 2
res['fraction_of_0.01_perturbations_within_0.3dex'] = round(ok / 2000, 4)
# (2) transversal gates
G = np.array([[1, 1, 1, 0], [0, 1, 2, 1]])
C = sorted({tuple((a * G[0] + b * G[1]) % 3) for a in range(3) for b in range(3)})
code = []
for j in range(3):
    psi = np.zeros(27, complex)
    for c in C:
        if c[0] == j: psi[c[1] * 9 + c[2] * 3 + c[3]] = 1
    code.append(psi / np.linalg.norm(psi))
Cm = np.array(code).T
Xg = np.roll(np.eye(3), 1, axis=0); Zg = np.diag([1, w, w * w]); S = np.diag([1, 1, w]); Fg = np.array([[w ** (i * k) for k in range(3)] for i in range(3)]) / np.sqrt(3)
Mul2 = np.zeros((3, 3)); [Mul2.__setitem__(((2 * x) % 3, x), 1) for x in range(3)]
gates = {'X': Xg, 'Z': Zg, 'S=diag(1,1,w)': S, 'F': Fg, 'M2:|x>->|2x>': Mul2}
tg = {}
for name, U in gates.items():
    U3 = np.kron(np.kron(U, U), U)
    img = U3 @ Cm
    proj = Cm @ Cm.conj().T @ img
    preserved = np.allclose(proj, img, atol=1e-9)
    if preserved:
        Lg = Cm.conj().T @ img
        tg[name] = dict(transversal=True, logical=np.round(Lg, 4).tolist().__str__())
    else:
        tg[name] = dict(transversal=False)
res['transversal_gates'] = tg
# (3) spreads
J = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [2, 0, 0, 0], [0, 2, 0, 0]])
pts = [np.array(v) for v in itertools.product(range(3), repeat=4) if any(v) and v[next(i for i in range(4) if v[i])] == 1]
def nrm(v):
    v = v % 3; i = next(k for k in range(4) if v[k]); return tuple((v * (1 if v[i] == 1 else 2)) % 3)
perp = lambda a, b: int(np.array(a) @ J @ np.array(b)) % 3 == 0
lines = sorted({frozenset(nrm((x * a + y * b) % 3) for x in range(3) for y in range(3) if (x, y) != (0, 0))
                for a in pts for b in pts if nrm(a) != nrm(b) and perp(a, b)}, key=sorted)
P = [tuple(p) for p in pts]
spreads = []
def search(rem, chosen):
    if not rem: spreads.append(frozenset(chosen)); return
    x = min(rem)
    for L in lines:
        if x in L and L <= rem: search(rem - L, chosen + [L])
search(frozenset(P), [])
res['W33_spreads'] = len(spreads)
L2 = np.array([[2, 2], [2, 1]])
L2i = next(np.array(m).reshape(2, 2) for m in itertools.product(range(3), repeat=4) if np.array_equal((np.array(m).reshape(2, 2) @ L2) % 3, np.eye(2, dtype=int)))
M = np.zeros((4, 4), int); M[:2, :2] = L2; M[2:, 2:] = L2i.T % 3
img_line = lambda L: frozenset(nrm(M @ np.array(q)) for q in L)
inv_sp = [s for s in spreads if frozenset(img_line(L) for L in s) == s]
fixed = [L for L in lines if img_line(L) == L]
res['spreads_invariant_under_AME_involution'] = len(inv_sp)
res['invariant_spreads_containing_all_4_fixed_lines'] = sum(1 for s in inv_sp if all(L in s for L in fixed))
two = [sp for sp in spreads if all(L in sp for L in fixed)]
res['spreads_containing_the_4_fixed_lines'] = len(two)
res['those_two_spreads_meet_in_exactly_the_fixed_lines'] = len(two) == 2 and set(two[0] & two[1]) == set(fixed)
res['each_of_the_two_spreads_invariant'] = all(frozenset(img_line(L) for L in sp) == sp for sp in two)
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12863a_texture_gates_spreads.json'), 'w'), indent=1, default=str)
