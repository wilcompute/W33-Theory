r"""Pass 12875b.
(1+4) Tian-Yau family texture at and near the Fermat point: the 15 allowed symmetric triples among the 9 invariant deformations
    (pass 12874a) with random O(1) couplings; Yukawa matrices Y^(k)_ij = y_ijk for each family k used as Higgs; ranks at the
    Fermat point and singular-value ratios when the forbidden entries are switched on with strength t (first order in a
    symmetry-breaking deformation).
(5) Held-out test: CKM from the mass models.  Up and down Yukawas share the rank-one direction u = (1,1,1)/sqrt3; corrections
    generic (up) and S3 doublet (down) [structured model] or generic for both; eps per sector fixed beforehand by matching the
    median m2/m3 to data; then the distributions of |V_us|, |V_cb|, |V_ub| from the left singular vectors.  Observed 0.2250,
    0.0410, 0.00369 (PDG)."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
rng = np.random.default_rng(128752)
prev = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12874a_twisted_selection_robust.json')))
names = prev['invariant_deformations']
idx = {n: i for i, n in enumerate(names)}
# reconstruct allowed triples (recompute with the same rule)
ax = [0, 0, 1, 2]
A4 = list(itertools.product(range(3), repeat=4))
def ychar(a):
    b = [0] * 4; b[0] = -a[0]; b[1] = -a[1]; b[3] = -a[2]; b[2] = -a[3]; return b
def parse(nm):
    t, c = eval(nm); return t, c
def char(d, a):
    t, c = d; b = ychar(a)
    if t == 'x': return sum(a[i] for i in c) % 3
    if t == 'y': return sum(b[i] for i in c) % 3
    return (a[c[0]] + b[c[1]]) % 3
D = [parse(n) for n in names]
vec = [tuple(char(d, a) for a in A4) for d in D]
allowed = {t for t in itertools.combinations_with_replacement(range(9), 3) if all((vec[t[0]][k] + vec[t[1]][k] + vec[t[2]][k]) % 3 == 0 for k in range(len(A4)))}
res['allowed_triples'] = len(allowed)
def tensor(t_break):
    Y = np.zeros((9, 9, 9), complex)
    for tr in itertools.combinations_with_replacement(range(9), 3):
        val = (rng.normal() + 1j * rng.normal()) * (1.0 if tr in allowed else t_break)
        for p in set(itertools.permutations(tr)): Y[p] = val
    return Y
ranks = []
for _ in range(50):
    Y = tensor(0.0)
    ranks.append([int(np.linalg.matrix_rank(Y[:, :, k], tol=1e-9)) for k in range(9)])
res['Fermat_point_Yukawa_ranks_per_higgs_family'] = sorted(set(tuple(r) for r in ranks))[:3]
res['Fermat_point_rank_by_higgs'] = {names[k]: sorted({r[k] for r in ranks}) for k in range(9)}
sv = {}
for t in (0.0, 0.01, 0.1):
    rat = []
    for _ in range(200):
        Y = tensor(t); s = np.linalg.svd(Y[:, :, idx["('xy', (2, 2))"]], compute_uv=False); s = s / s[0]
        rat.append(s[:4])
    sv[str(t)] = [float(f'{x:.3e}') for x in np.median(np.array(rat), axis=0)]
res['singular_values_higgs_xy22_vs_t'] = sv
# (5) CKM
cg = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
D1, D2 = np.diag([1, -1, 0]) / np.sqrt(2), np.diag([1, 1, -2]) / np.sqrt(6)
O = lambda a, b, c: np.array([[0, c, b], [c, 0, a], [b, a, 0]], float)
O1, O2 = O(1, -1, 0) / 2, O(1, 1, -2) / np.sqrt(12)
u = np.ones(3) / np.sqrt(3)
gen = lambda: cg(3, 3) / np.sqrt(2)
dbl = lambda: sum(x * M for x, M in zip(cg(4) / np.sqrt(2), (D1, D2, O1, O2)))
def Y(kind, eps): return np.outer(u, u) + eps * (gen() if kind == 'generic' else dbl()) + eps ** 2 * gen()
def med_ratio(kind, eps):
    r = []
    for _ in range(3000):
        s = np.linalg.svd(Y(kind, eps), compute_uv=False); r.append(s[1] / s[0])
    return np.median(r)
target = {'up': 0.619 / 171.7, 'down': 0.055 / 2.89}
def fit_eps(kind, tgt):
    lo, hi = 1e-4, 1.0
    for _ in range(30):
        mid = np.sqrt(lo * hi)
        if med_ratio(kind, mid) < tgt: lo = mid
        else: hi = mid
    return np.sqrt(lo * hi)
obs = {'Vus': 0.2250, 'Vcb': 0.0410, 'Vub': 0.00369}
ck = {}
for mname, (ku, kd) in (('structured (up generic, down doublet)', ('generic', 'doublet')), ('all generic', ('generic', 'generic'))):
    eu, ed = fit_eps(ku, target['up']), fit_eps(kd, target['down'])
    V = []
    for _ in range(6000):
        Uu, su, _ = np.linalg.svd(Y(ku, eu)); Ud, sd, _ = np.linalg.svd(Y(kd, ed))
        M = np.abs(Uu.conj().T @ Ud)              # rows/cols ordered heavy -> light; physical order light -> heavy
        M = M[::-1, ::-1]
        V.append((M[0, 1], M[1, 2], M[0, 2]))
    V = np.log10(np.array(V))
    ck[mname] = dict(eps_up=round(float(eu), 4), eps_down=round(float(ed), 4),
                     medians={k: float(f'{10 ** np.median(V[:, i]):.3e}') for i, k in enumerate(obs)},
                     percentiles={k: round(float(np.mean(V[:, i] < np.log10(v))), 3) for i, (k, v) in enumerate(obs.items())})
res['ckm_held_out'] = ck
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12875b_ty_texture_ckm.json'), 'w'), indent=1, default=str)
