r"""Pass 12865b.
(2) Belief propagation for the [3240, 501] reconstruction code: variables = 540 edge signs, factors = 3240 noisy triangle
    parities (flip probability p).  Gauge fixed by pinning the 27 edges at vertex 0 and one edge for each of the 12 vertices
    orthogonal to vertex 0 (39 pins = the 39 gauge dimensions).  Sum-product in the log-likelihood domain, then compare the
    success rate with the bit-flipping decoder of pass 12864b.
(4) Democracy audit: one breaking parameter delta per sector with m2/m3 ~ delta and m1/m3 ~ delta^2 means m1 m3 = m2^2.
    Running masses at M_Z (Xing, Zhang, Zhou 2008 / PDG-style central values)."""
import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12864b_error_corrected_reconstruction.py')).read().split('sim = []')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = {}
A = np.array(inc)
# gauge pins
pins = {}
for a in range(1, 40):
    if not orth[0, a]: pins[eidx(0, a)] = 0
nb0 = [a for a in range(1, 40) if not orth[0, a]]
for v in range(1, 40):
    if orth[0, v]:
        u = next(x for x in nb0 if not orth[x, v]); pins[eidx(u, v)] = 0
res['pinned_edges'] = len(pins)
# the true x in this gauge: solve by propagation from the pinned edges using noise-free y (for scoring only)
def gauge_fix_truth():
    x = np.full(len(edges), -1)
    for e, val in pins.items(): x[e] = val
    changed = True
    while changed:
        changed = False
        for t, (e1, e2, e3) in enumerate(inc):
            known = [x[e1] >= 0, x[e2] >= 0, x[e3] >= 0]
            if sum(known) == 2:
                es = (e1, e2, e3); k = [i for i in range(3) if not known[i]][0]
                x[es[k]] = (ytrue[t] ^ x[es[(k + 1) % 3]] ^ x[es[(k + 2) % 3]]) & 1; changed = True
    return x
xg = gauge_fix_truth()
res['gauge_fixed_truth_complete'] = bool((xg >= 0).all())
consistent = not ((xg[A[:, 0]] ^ xg[A[:, 1]] ^ xg[A[:, 2]] ^ ytrue).astype(bool)).any()
res['gauge_fixed_truth_consistent'] = bool(consistent)
def bp(y, p, iters=40):
    nE, nT = len(edges), len(inc)
    prior = np.zeros(nE)
    for e, val in pins.items(): prior[e] = 30.0 * (1 - 2 * val)            # strong pin (LLR > 0 means x = 0)
    Ly = np.log((1 - p) / p) * (1 - 2 * y.astype(float))                    # LLR of each parity being y
    m_te = np.zeros((nT, 3))                                                # factor -> edge messages
    for _ in range(iters):
        tot = prior.copy()
        for k in range(3): np.add.at(tot, A[:, k], m_te[:, k])
        m_et = tot[A] - m_te                                                # edge -> factor
        th = np.tanh(np.clip(m_et, -30, 30) / 2)
        new = np.zeros_like(m_te)
        for k in range(3):
            o = [j for j in range(3) if j != k]
            prod = th[:, o[0]] * th[:, o[1]] * np.tanh(Ly / 2)
            new[:, k] = 2 * np.arctanh(np.clip(prod, -0.999999, 0.999999))
        m_te = 0.5 * m_te + 0.5 * new
    tot = prior.copy()
    for k in range(3): np.add.at(tot, A[:, k], m_te[:, k])
    return (tot < 0).astype(np.uint8)
rng = np.random.default_rng(128651)
sim = []
for p in (0.05, 0.12, 0.16, 0.2, 0.24, 0.28):
    okb, okf = 0, 0
    for _ in range(30):
        y = ytrue ^ (rng.random(len(ytrue)) < p).astype(np.uint8)
        okb += success(bp(y, p)); okf += success(decode(y))
    sim.append(dict(p=p, bp_success=okb / 30, bitflip_success=okf / 30))
res['decoders'] = sim
# (4) democracy audit
masses = {'up': (1.27e-3, 0.619, 171.7), 'down': (2.90e-3, 0.055, 2.89), 'lepton': (0.487e-3, 0.1027, 1.746)}
aud = {}
for k, (m1, m2, m3) in masses.items():
    d = m2 / m3
    aud[k] = dict(delta=round(d, 5), m1_over_m3=float(f'{m1 / m3:.3e}'), delta_squared=float(f'{d * d:.3e}'), ratio_m1m3_over_m2sq=round(m1 * m3 / m2 ** 2, 3))
res['democracy_audit_MZ'] = aud
res['single_delta_all_sectors'] = max(a['delta'] for a in aud.values()) / min(a['delta'] for a in aud.values())
res['delta_squared_rule_within_factor_3'] = {k: (1 / 3 < a['ratio_m1m3_over_m2sq'] < 3) for k, a in aud.items()}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12865b_bp_decoder_democracy_audit.json'), 'w'), indent=1)
