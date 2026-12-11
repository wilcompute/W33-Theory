r"""Pass 12848f -- N71 Yukawa textures through order 5 from the Orbifolder selection rules (N71_ho.log = all U(1)-allowed
Q x H s^n, n <= 2, expanded over degenerate singlet copies), plus D-flatness of the needed singlet vevs.

Physics question (V_tb): at order 3 the up sector is rank one along the untwisted doublet Q_1 = F_1 (top), while the down
trilinears couple only the twisted doublets F_150, F_162.  Do order-4/5 terms give F_1 a down-type coupling, and through which
d^c and H_d?  If F_1 couples to the same d^c/H_d as the trilinears, the down matrix in the (F_1, F_150, F_162) x (d^c) block is
[[e1, e2], [y, 0], [0, y']] and |V_tb| ~ 1 requires e/y >> 1 (the massless down state lies along n ~ (y y', -e1 y', -e2 y)).
"""
import re, json, os, itertools
import numpy as np
from fractions import Fraction as F
from scipy.optimize import linprog
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
log = open(os.path.join(HERE, 'orbifolder_runs', 'N71_ho.log'), encoding='utf-8', errors='replace').read()
done = re.findall(r'done: "create coupling\(([^)]*)\)"[^\n]*\n\s*\n?\s*(\d+) couplings created', log)
tested = {c.strip(): int(k) for c, k in done}
allowed = sorted(c for c, k in tested.items() if k > 0)
u1 = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12848_N71_higher_order_u1.json')))
batch = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12848b_N71_batch.json')))
Q = ['F_1', 'F_150', 'F_162']
uc = ['F_4', 'F_151', 'F_163']; dc = ['F_30', 'F_48', 'F_85', 'F_94', 'F_109', 'F_154', 'F_166']
res = {'batch_size': len(batch), 'tested': len(tested), 'allowed_count': len(allowed), 'allowed': allowed}
tex = {'up': {}, 'down': {}}
for c in allowed:
    f = c.split(); a, b, h = f[:3]; s = f[3:]
    tag = 'up' if b in uc else 'down'
    key = '%s %s' % (a, b)
    tex[tag].setdefault(key, []).append({'H': h, 'singlets': s, 'order': len(f)})
for tag in tex:
    for k in tex[tag]: tex[tag][k].sort(key=lambda e: e['order'])
res['textures'] = {tag: {k: v[:6] for k, v in tex[tag].items()} for tag in tex}
res['min_order'] = {tag: {k: v[0]['order'] for k, v in tex[tag].items()} for tag in tex}
res['untested'] = [c for c in batch if c not in tested]
res['untested_all_down_F162_F109'] = all(c.startswith('F_162 F_109') for c in res['untested'])
res['up_rank_through_order5'] = len(tex['up'])
res['top_doublet_down_couplings'] = {k: v for k, v in tex['down'].items() if k.startswith('F_1 ')}
# D-flatness (U(1)s incl. anomalous FI): LP for nonnegative singlet multiplicities, non-anomalous charges 0, anomalous < 0 / > 0
qs = np.array([[float(F(x)) for x in q] for q in u1['singlet_classes']]); names = [f[0] for f in u1['singlet_class_fields']]
Aeq = np.vstack([qs[:, 1:].T, qs[:, 0]])
def lp(sign, force=None):
    b = np.zeros(9); b[-1] = sign; bnd = [(0, None)] * len(qs)
    if force: bnd[names.index(force)] = (0.01, None)
    r = linprog(np.ones(len(qs)), A_eq=Aeq, b_eq=b, bounds=bnd)
    return None if r.status else {names[i]: round(x / min(v for v in r.x if v > 1e-9), 3) for i, x in enumerate(r.x) if x > 1e-9}
res['FI_flat_direction_neg'] = lp(-1); res['FI_flat_direction_pos'] = lp(+1)
singl = sorted({x for c in allowed for x in c.split()[3:]})
cls_of = {f: fl[0] for fl in u1['singlet_class_fields'] for f in fl}
res['FI_flat_with_each_needed_singlet'] = {s: lp(-1, cls_of[s]) is not None for s in singl}
# illustrative V_tb vs e/y for the 3x2 block
def vtb(r):
    y, yp = 1.0, 1.0; e1, e2 = r, 0.8 * r
    M = np.array([[e1, e2], [y, 0], [0, yp]])
    U, S, Vh = np.linalg.svd(M)
    return abs(U[0, 0])     # overlap of the top doublet e1 with the heaviest down left-vector
res['Vtb_vs_e_over_y'] = {str(r): round(vtb(r), 4) for r in (0.1, 0.5, 1, 2, 5, 10, 50)}
print(json.dumps({k: v for k, v in res.items() if k != 'allowed'}, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12848f_N71_textures.json'), 'w'), indent=1)
