r"""Pass 12876b.
(1) CKM rescue: up and down share the correction matrix partially (A_d = rho A_u + sqrt(1-rho^2) A'), and the down rank-one
    direction is tilted from u by angle theta.  Grid over (rho, theta); eps fixed per sector from m2/m3 as before; medians of
    |V_us|, |V_cb|, |V_ub| and the best grid point.
(2) Koide near the Fermat point: lepton Yukawa = the 3 x 3 block of the rank-3 Tian-Yau texture (Higgs x2y2) with random allowed
    couplings plus forbidden couplings at strength t; fraction of samples with |Q - 2/3| < 0.01 versus a random 3x3 baseline.
(3) Rank-1 quantum 4-colouring of the Witting orthogonality graph: optimise 40 unitary bases {psi_{v,c}} minimising
    sum_{v~w} sum_c |<psi_{v,c}|psi_{w,c}>|^2 by block-coordinate Riemannian descent; report the best residual.
(4) E8 hexagons: for every triangle of pairwise non-orthogonal states, the number of root triples alpha + beta + gamma = 0 with
    one root from each hexagon (A2 subsystems through the triangle), by |arg Delta| and sign."""
import json, os, io, contextlib, itertools
import numpy as np
from scipy.linalg import expm
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
rng = np.random.default_rng(128761)
cg = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
# (1)
u = np.ones(3) / np.sqrt(3)
def tilt(theta):
    axis = np.array([1., -1, 0]) / np.sqrt(2); w2 = np.cross(u, axis)
    return np.cos(theta) * u + np.sin(theta) * axis
def ck(rho, theta, eu=0.002, ed=0.0107, n=1500):
    out = []
    ud = tilt(theta)
    for _ in range(n):
        Au = cg(3, 3) / np.sqrt(2); Ad = rho * Au + np.sqrt(1 - rho ** 2) * cg(3, 3) / np.sqrt(2)
        Yu = np.outer(u, u) + eu * Au + eu ** 2 * cg(3, 3) / np.sqrt(2)
        Yd = np.outer(ud, ud) + ed * Ad + ed ** 2 * cg(3, 3) / np.sqrt(2)
        Uu = np.linalg.svd(Yu)[0]; Ud = np.linalg.svd(Yd)[0]
        M = np.abs(Uu.conj().T @ Ud)[::-1, ::-1]
        out.append((M[0, 1], M[1, 2], M[0, 2]))
    return np.median(np.array(out), axis=0)
obs = np.array([0.2250, 0.0410, 0.00369])
grid = []
for rho in (0.0, 0.9, 0.99, 0.999):
    for theta in (0.0, 0.02, 0.04, 0.06, 0.1):
        m = ck(rho, theta)
        grid.append(dict(rho=rho, theta=theta, Vus=round(float(m[0]), 4), Vcb=round(float(m[1]), 4), Vub=round(float(m[2]), 5),
                         log_err=round(float(np.sum(np.abs(np.log10(m / obs)))), 3)))
res['ckm_grid'] = grid
res['ckm_best'] = min(grid, key=lambda g: g['log_err'])
# (2) Koide near Fermat
prev = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12875b_ty_texture_ckm.json')))
src = open(os.path.join(HERE, 'explore_pass12875b_ty_texture_ckm.py')).read().split('ranks = []')[0]
_k = dict(res)
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = _k
def koideQ(m): return float(np.sum(m) / np.sum(np.sqrt(m)) ** 2)
kh = idx["('xy', (2, 2))"]
fr = {}
for t in (0.0, 0.1, 0.3, 1.0):
    hits, tot = 0, 0
    for _ in range(3000):
        Y = tensor(t)[:, :, kh]
        s = np.linalg.svd(Y, compute_uv=False)[:3]
        if s[2] < 1e-12: continue
        tot += 1; hits += abs(koideQ(s) - 2 / 3) < 0.01
    fr[str(t)] = round(hits / max(tot, 1), 4)
base = 0
for _ in range(3000):
    s = np.linalg.svd(cg(3, 3), compute_uv=False); base += abs(koideQ(s) - 2 / 3) < 0.01
res['koide_fraction_TY_rank3_block_vs_t'] = fr
res['koide_fraction_random_3x3'] = round(base / 3000, 4)
# (3) colouring optimisation
src2 = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
_k = dict(res)
with contextlib.redirect_stdout(io.StringIO()):
    exec(src2)
res = _k
VW = [rays[r] / np.linalg.norm(rays[r]) for r in range(40)]
GW = np.array([[np.vdot(VW[a], VW[b]) for b in range(40)] for a in range(40)])
OW = np.abs(GW) < 1e-9; np.fill_diagonal(OW, False)
nbrs = [np.nonzero(OW[v])[0] for v in range(40)]
def solve_colouring(iters=400, restarts=6):
    best = None
    for _ in range(restarts):
        Us = [np.linalg.qr(cg(4, 4))[0] for _ in range(40)]
        for it in range(iters):
            for v in range(40):
                # cost for v: sum_c psi_c^dag P_c psi_c, P_c = sum_{w~v} |psi_{w,c}><psi_{w,c}|
                P = [sum(np.outer(Us[w][:, c], Us[w][:, c].conj()) for w in nbrs[v]) for c in range(4)]
                U = Us[v]
                for _s in range(3):
                    Gr = np.column_stack([P[c] @ U[:, c] for c in range(4)])
                    Om = U.conj().T @ Gr; Om = Om - Om.conj().T
                    U = U @ expm(-0.2 * Om)
                Us[v] = U
        cost = sum(abs(np.vdot(Us[v][:, c], Us[w][:, c])) ** 2 for v in range(40) for w in nbrs[v] if w > v for c in range(4))
        if best is None or cost < best: best = cost
    return best
res['quantum_4_colouring_best_residual'] = float(f'{solve_colouring():.3e}')
res['quantum_4_colouring_found'] = res['quantum_4_colouring_best_residual'] < 1e-6
# (4) E8 hexagons: Eisenstein gauge
nz = ~OW & ~np.eye(40, dtype=bool)
phase = {0: 0.0}; q = [0]
while q:
    a = q.pop(0)
    for b in range(40):
        if b in phase or not nz[a, b]: continue
        phase[b] = (np.pi / 2 - np.angle(GW[a, b])) + phase[a]; q.append(b)
VE = [np.exp(1j * phase[k]) * VW[k] for k in range(40)]
z6 = [np.exp(1j * np.pi * k / 3) for k in range(6)]
lift = lambda a: [np.sqrt(2) * z * VE[a] for z in z6]
tab = {}
for a, b, c in itertools.combinations(range(40), 3):
    if OW[a, b] or OW[b, c] or OW[a, c]: continue
    D = GW[a, b] * GW[b, c] * GW[c, a]
    key = int(round(np.degrees(np.angle(D))))
    n0 = sum(1 for x in lift(a) for y in lift(b) for z in lift(c) if np.allclose(x + y + z, 0))
    tab.setdefault(key, set()).add(n0)
res['A2_root_triples_through_triangle_by_argDelta'] = {k: sorted(v) for k, v in sorted(tab.items())}
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12876b_ckm_koide_coloring_hexagons.json'), 'w'), indent=1, default=str)
