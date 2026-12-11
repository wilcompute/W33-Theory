r"""Pass 12867b -- soft-decision belief propagation for the W(3,3) reconstruction.  Each triangle's evidence is the count
difference n+ - n- with the known class bias b (0.866 for 30-degree, 0.693 for 90-degree triangles, times the visibility v):
LLR = (n+ - n-) log((1+b v)/(1-b v)), clipped; plus an optional systematic-error floor (LLR capped at log((1-q)/q)).
Compare with hard-decision BP (pass 12866b) under the same simulated data."""
import json, os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12866b_protocol_simulation.py')).read().split('rows = []')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = {}
bias_cls = np.where(hyp == 1, 0.693, 0.866)
def counts(eps, vis, N, drift):
    if not drift:
        prep = [ru(eps) @ Vr[k] for k in range(40)]; post = [ru(eps) @ Vr[k] for k in range(40)]; refl = [ru(eps) for _ in range(40)]
    d = np.zeros(len(tris))
    for t, (a, b, c) in enumerate(tris):
        if drift: pa, pc, Vb = ru(eps) @ Vr[a], ru(eps) @ Vr[c], ru(eps)
        else: pa, pc, Vb = prep[a], post[c], refl[b]
        Rb = Vb @ (np.eye(4) - 2 * np.outer(Vr[b], Vr[b].conj())) @ Vb.conj().T
        a0, a1 = np.vdot(pc, pa), np.vdot(pc, Rb @ pa)
        base = (abs(a0) ** 2 + abs(a1) ** 2) / 4; inter = vis * np.real(np.conj(a0) * (-1j) * a1) / 2
        pp, pm = max(base + inter, 0), max(base - inter, 0)
        n = rng.multinomial(N, [pp, pm, max(0, 1 - pp - pm)]); d[t] = n[0] - n[1]
    return d
def bp_soft(Ly, iters=40):
    nE, nT = len(edges), len(inc)
    prior = np.zeros(nE)
    for e, val in pins.items(): prior[e] = 30.0 * (1 - 2 * val)
    m_te = np.zeros((nT, 3))
    for _ in range(iters):
        tot = prior.copy()
        for k in range(3): np.add.at(tot, A[:, k], m_te[:, k])
        m_et = tot[A] - m_te
        th = np.tanh(np.clip(m_et, -30, 30) / 2)
        new = np.zeros_like(m_te)
        for k in range(3):
            o = [j for j in range(3) if j != k]
            new[:, k] = 2 * np.arctanh(np.clip(th[:, o[0]] * th[:, o[1]] * np.tanh(Ly / 2), -0.999999, 0.999999))
        m_te = 0.5 * m_te + 0.5 * new
    tot = prior.copy()
    for k in range(3): np.add.at(tot, A[:, k], m_te[:, k])
    return (tot < 0).astype(np.uint8)
sgn_to_bit = lambda d: (((d > 0).astype(np.uint8)) ^ hyp.astype(np.uint8) ^ (1 if flip else 0)).astype(np.uint8)
rows = []
for drift in (False, True):
    for eps, vis, N in ((0.2, 1.0, 20), (0.2, 1.0, 40), (0.15, 0.8, 20), (0.1, 0.8, 10), (0.0, 0.8, 10), (0.0, 1.0, 5)):
        hard, soft, trials = 0, 0, 8
        for _ in range(trials):
            d = counts(eps, vis, N, drift)
            ties = d == 0
            dd = d.copy(); dd[ties] = rng.choice([-1, 1], size=ties.sum())
            y = sgn_to_bit(dd)
            perr = max(0.02, min(0.3, float(np.mean(y != ytrue))))
            hard += success(bp(y, perr))
            # soft: LLR on the equation bit; the sign convention of the bit follows the sign of d (flip by hyp/flip)
            b = np.clip(bias_cls * vis, 1e-3, 0.999)
            llr = np.abs(d) * np.log((1 + b) / (1 - b))
            llr = np.minimum(llr, np.log((1 - 0.08) / 0.08))           # systematic-error floor q = 8%
            yb = sgn_to_bit(np.where(d == 0, 1, d))
            Ly = np.where(d == 0, 0.0, llr) * (1 - 2 * yb.astype(float))
            soft += success(bp_soft(Ly))
        rows.append(dict(drift=drift, eps=eps, visibility=vis, photons_per_triangle=N, hard_bp=hard / trials, soft_bp=soft / trials))
res['soft_vs_hard'] = rows
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12867b_soft_decoder.json'), 'w'), indent=1)
