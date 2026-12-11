r"""Pass 12863b.
(4) Breaking trinification in the three-generation model W2_13 by a vev in a (3,3bar,1): restrict all weights (SU(3)^3 Cartan
    + the three U(1) charges) to the Cartan subalgebra left unbroken by the vev and count states with no partner of opposite
    weight (a lower bound on the chiral content that survives; 0 means the abelian content is vector-like).  Vevs: rank one /
    rank three, in the U(1)-neutral generation bifundamental or in the charge-4 exotic one.  Separately for the 3 x 27 and for
    the exotics.
(5) Single-photon Kirkwood-Dirac measurement of Delta = <a|b><b|c><c|a>: which-path qubit, reflection U_b = 1 - 2P_b in one arm,
    postselection on |c>, control read in the Y basis.  Interference term = 2 Im Delta.  Exact outcome probabilities, shots for a
    5.8 sigma sign per triangle, total for the 501-triangle reconstruction, time at 1 kHz detected single photons."""
import json, os, io, contextlib, itertools, re
import numpy as np
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
spec = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12858b_cycle_test_and_orbifolds.json')))['two_wilson_lines_W2_13']['spectrum']
e3 = np.eye(3) - 1 / 3
states = []          # (weight vector, multiplicity, tag)
for s in spec:
    m = re.match(r'(\d+) \(([^)]*)\)(?: q=\(([^)]*)\))?', s)
    n = int(m.group(1)); r = [int(x) for x in m.group(2).split(',')]; q = [float(eval(x)) for x in m.group(3).split(',')] if m.group(3) else [0, 0, 0]
    hid = abs(r[3]) if len(r) > 3 else 1
    per = []
    for f in range(3):
        if abs(r[f]) == 3: per.append([np.sign(r[f]) * e3[k] for k in range(3)])
        else: per.append([np.zeros(3)])
    vis = tuple(r[:3])
    neutral = all(abs(x) < 1e-9 for x in q)
    cyc = neutral and vis in ((1, 3, -3), (-3, 1, 3), (3, -3, 1))
    for a in per[0]:
        for b in per[1]:
            for c in per[2]:
                states.append((np.concatenate([a, b, c, q]), n * hid, 'gen' if cyc else 'exotic'))
def unmatched(vevs, tag=None):
    V = np.array(vevs)
    # unbroken Cartan: orthogonal complement of the vev weights inside (traceless SU(3)^3) + U(1)^3
    basis = []
    for f in range(3):
        basis += [np.concatenate([np.zeros(3 * f), v, np.zeros(3 * (2 - f)), np.zeros(3)]) for v in (np.array([1, -1, 0]), np.array([1, 1, -2]))]
    basis += [np.concatenate([np.zeros(9), np.eye(3)[k]]) for k in range(3)]
    Bm = np.array(basis)
    if len(V):
        coef = V @ Bm.T
        u, s, vh = np.linalg.svd(coef)
        keep = vh[(s > 1e-9).sum():]
        Bm = keep @ Bm
    cnt = Counter()
    for wv, n, t in states:
        if tag and t != tag: continue
        cnt[tuple(np.round(Bm @ wv, 6))] += n
    return int(sum(max(0, cnt[k] - cnt.get(tuple(-x if x else 0.0 for x in k), 0)) for k in cnt)), len(Bm)
def vev_weights(q, rank):
    return [np.concatenate([e3[k], -e3[k], np.zeros(3), q]) for k in range(rank)]
cases = {'no vev': [], 'rank1 neutral (3,3b,1)': vev_weights([0, 0, 0], 1), 'rank3 neutral (3,3b,1)': vev_weights([0, 0, 0], 3),
         'rank1 exotic (3,3b,1) q=(4,0,0)': vev_weights([4, 0, 0], 1), 'rank3 exotic (3,3b,1) q=(4,0,0)': vev_weights([4, 0, 0], 3)}
out = {}
for k, v in cases.items():
    tot, d = unmatched(v); g, _ = unmatched(v, 'gen'); x, _ = unmatched(v, 'exotic')
    out[k] = dict(unbroken_cartan_dim=d, unmatched_all=tot, unmatched_3x27=g, unmatched_exotics=x)
res['breaking_W2_13'] = out
# (5) KD single photon
_saved = dict(res)
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
Vr = [rays[r] / np.linalg.norm(rays[r]) for r in range(40)]
Gm = np.array([[np.vdot(Vr[a], Vr[b]) for b in range(40)] for a in range(40)])
orth = np.abs(Gm) < 1e-9
res = _saved
def kd(a, b, c):
    A = Vr[a]; Pb = np.outer(Vr[b], Vr[b].conj()); Ub = np.eye(4) - 2 * Pb
    amp0 = np.vdot(Vr[c], A); amp1 = np.vdot(Vr[c], Ub @ A)
    # control state (|0> + |1>)/sqrt2, project control on (|0> -+ i|1>)/sqrt2 (Y basis) and the photon on |c>
    pp = abs((amp0 - 1j * amp1) / 2) ** 2; pm = abs((amp0 + 1j * amp1) / 2) ** 2
    D = Gm[a, b] * Gm[b, c] * Gm[c, a]
    return pp, pm, D
rows = {}
for a, b, c in itertools.combinations(range(40), 3):
    if orth[a, b] or orth[b, c] or orth[a, c]: continue
    pp, pm, D = kd(a, b, c)
    key = int(round(abs(np.degrees(np.angle(D)))))
    if key in rows: continue
    post = pp + pm; bias = (pp - pm) / post
    z = 5.8
    rows[key] = dict(postselection_prob=round(float(post), 4), Y_bias=round(float(bias), 4), Im_Delta=round(float(D.imag), 5),
                     detected_shots_5p8sigma=int(np.ceil((z / abs(bias)) ** 2)), prepared_photons=int(np.ceil((z / abs(bias)) ** 2 / post)))
    if len(rows) == 2: break
res['kd_single_photon'] = rows
frac90 = 360 / 3240
per = (1 - frac90) * rows[30]['prepared_photons'] + frac90 * rows[90]['prepared_photons']
res['reconstruction_prepared_photons'] = int(501 * per)
res['reconstruction_minutes_at_1kHz'] = round(501 * per / 1000 / 60, 2)
res['bias_equals_2ImDelta_over_post'] = all(abs(r['Y_bias'] - (-2 * r['Im_Delta'] / r['postselection_prob'])) < 1e-3 or
                                            abs(r['Y_bias'] - (2 * r['Im_Delta'] / r['postselection_prob'])) < 1e-3 for r in rows.values())
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12863b_breaking_chirality_kd.json'), 'w'), indent=1)
