r"""Pass 12882b -- fast version of 12882a.  Precompute the invariant 6x6x6 intersection tensor T and c2 vector of the Tian-Yau cover
(coordinates: invariant lattice of Sx (3) + invariant lattice of Sy (3), built from scratch in 12882a), enumerate all invariant
divisors with coefficients in [-3,3]^6 of quotient index -1, all determinant-trivial balanced triples, and for each triple search
the REAL ample cone (product of the surfaces' ample cones: positive on all 27 lines of each surface) for J with
L1.J^2 = L2.J^2 = 0 (then also L3), by SLSQP with linear cone constraints and random restarts.  Necessary Bianchi check
(c2(X) - c2(V)).J >= 0."""
import json, os, io, contextlib, itertools
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12882a_balanced_tianyau_bundles.py')).read().split('# ampleness on a surface')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
base = dict(res)
res = {k: base[k] for k in base if k.startswith(('x_', 'y_', 'check', 'parallel', 'disjoint'))}
E = np.eye(6)
def split(v): return (v[:3], v[3:])
T = np.zeros((6, 6, 6))
for i in range(6):
    for j in range(6):
        for k in range(6): T[i, j, k] = tri(split(E[i]), split(E[j]), split(E[k]))
c2 = np.array([c2dot(split(E[i])) for i in range(6)])
cub = lambda D: np.einsum('ijk,i,j,k->', T, D, D, D)
def qindex(D): return (cub(D) / 6 + c2 @ D / 12) / 3
res['T_symmetric'] = bool(np.allclose(T, np.transpose(T, (1, 0, 2))) and np.allclose(T, np.transpose(T, (0, 2, 1))))
res['parallel_L1_index_check'] = round(float(qindex(np.concatenate([-X['H'], Uy]))), 6)
# ampleness constraints: pairings with all lines on each surface are linear in J
lx = np.array([X['K'].T @ Q @ X['line_cls'][a] for a in range(27)])     # rows: functional on x-coords
ly = np.array([Y['K'].T @ Q @ Y['line_cls'][a] for a in range(27)])
Acone = np.zeros((54, 6)); Acone[:27, :3] = lx; Acone[27:, 3:] = ly
R = 3
grid = np.array(list(itertools.product(range(-R, R + 1), repeat=6)), float)
cubs = np.einsum('ijk,ni,nj,nk->n', T, grid, grid, grid)
qi = (cubs / 6 + grid @ c2 / 12) / 3
sel = grid[np.abs(qi + 1) < 1e-9]
res['index_minus1_divisors'] = len(sel)
keyset = {tuple(np.round(v).astype(int)): v for v in sel}
triples = []
for i in range(len(sel)):
    for j in range(i + 1, len(sel)):
        L3 = -sel[i] - sel[j]
        k3 = tuple(np.round(L3).astype(int))
        if k3 in keyset and k3 > tuple(np.round(sel[j]).astype(int)):
            triples.append((sel[i], sel[j], L3))
res['balanced_triples'] = len(triples)
# quick necessary filter: for slope zero at ample J, each L_i.J^2 must change sign over the cone -> check sign at cone samples
rng = np.random.default_rng(128822)
def cone_samples(n):
    out = []
    while len(out) < n:
        x = np.concatenate([X['H'], Y['H']]) + rng.normal(scale=0.7, size=6)
        if np.all(Acone @ x > 0): out.append(x)
    return np.array(out)
Smp = cone_samples(3000)
def signs(L):
    A = np.einsum('ijk,i->jk', T, L); v = np.einsum('jk,nj,nk->n', A, Smp, Smp); return v.min() < 0 < v.max()
cand = [t for t in triples if all(signs(L) for L in t)]
res['triples_with_sign_changing_slopes'] = len(cand)
def solve(t):
    A1 = np.einsum('ijk,i->jk', T, t[0]); A2 = np.einsum('ijk,i->jk', T, t[1])
    best = None
    for s in range(15):
        x0 = Smp[rng.integers(len(Smp))]
        nrm = lambda x: np.sum(Acone @ x)
        f = lambda x: ((x @ A1 @ x) ** 2 + (x @ A2 @ x) ** 2) / nrm(x) ** 4
        cons = [dict(type='ineq', fun=lambda x: Acone @ x - 1e-3 * np.sum(Acone @ x))]
        r = minimize(f, x0, method='SLSQP', constraints=cons, options=dict(maxiter=500, ftol=1e-20))
        if best is None or r.fun < best.fun: best = r
    return best
found = []
for t in cand:
    r = solve(t)
    J = r.x
    if r.fun < 1e-14 and np.all(Acone @ J > 0):
        A = [np.einsum('ijk,i->jk', T, L) for L in t]
        c2V = -0.5 * sum(np.einsum('ijk,i,j,k->', T, L, L, J) for L in t)
        found.append(dict(L=[list(map(int, np.round(L))) for L in t], J=[round(float(v), 5) for v in J / np.sum(Acone @ J) * 100],
                          slopes=[float(f'{J @ a @ J:.2e}') for a in A], c2X_J=round(float(c2 @ J), 4), c2V_J=round(float(c2V), 4),
                          bianchi_necessary=bool(c2 @ J - c2V >= -1e-9), min_cone_margin=round(float(np.min(Acone @ J) / np.sum(Acone @ J)), 6)))
res['balanced_slope_zero_found'] = len(found)
res['bianchi_necessary_ok'] = sum(1 for f in found if f['bianchi_necessary'])
res['examples'] = found[:6]
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12882b_balanced_fast.json'), 'w'), indent=1, default=str)
