r"""Pass 12883d -- five-brane-free anomaly cancellation for the balanced Tian-Yau model by a hidden U(1) bundle.
Visible V = L1+L2+L3 (pass 12882, 9 certified triples, one symmetry class) leaves W = c2(X) - c2(V) = 36 line curves,
pairings (-18,0,0,-18,0,0) with the invariant divisors.  Hidden V' = L' + L'^{-1} in E8' (structure U(1), hidden E7 x U(1)):
c2(V') = -L'^2, so the five-brane class becomes W' = W + L'^2.  Integral L' in [-3,3]^6 with W' = 0 exactly: 36 (pass 12883c).
Polystability of V + V' needs ONE Kaehler class J with L1.J^2 = L2.J^2 = L'.J^2 = 0 strictly inside the ample cone: maximise the
ample margin t subject to the three equalities (SLSQP, many starts) and Newton-polish (3 equations, 6 unknowns).  Bogomolov
c2(V').J = W.J >= 0 is automatic.  Also the quotient index of L' (hidden 56-multiplets) is recorded."""
import json, os, io, contextlib, itertools
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12882b_balanced_fast.py')).read().split('res[\'balanced_slope_zero_found\']')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
cert = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12882e_balanced_certificate.json')))['certificates']
res = {}
rng = np.random.default_rng(128834)
def refine(Ls):
    As = [np.einsum('ijk,i->jk', T, L) for L in Ls]
    eqs = [dict(type='eq', fun=lambda x, A=A: (x[:6] @ A @ x[:6]) / np.sum(Acone @ x[:6]) ** 2) for A in As]
    eqs += [dict(type='ineq', fun=lambda x: Acone @ x[:6] - x[6] * np.sum(Acone @ x[:6])),
            dict(type='eq', fun=lambda x: np.sum(Acone @ x[:6]) - 100.0)]
    best = None
    for s in range(40):
        x0 = Smp[rng.integers(len(Smp))]; x0 = x0 / np.sum(Acone @ x0) * 100
        r = minimize(lambda x: -x[6], np.concatenate([x0, [0.0]]), method='SLSQP', constraints=eqs, options=dict(maxiter=1000, ftol=1e-15))
        if r.success and (best is None or r.x[6] > best.x[6]): best = r
    if best is None: return None
    J = best.x[:6]
    for _ in range(30):
        F = np.array([J @ A @ J for A in As]); Jac = np.array([2 * A @ J for A in As])
        J = J - np.linalg.pinv(Jac) @ F
    vol = J @ np.einsum('ijk,k->ij', T, J) @ J
    return dict(margin=float(np.min(Acone @ J) / np.sum(Acone @ J)), resid=max(float(abs(J @ A @ J) / vol) for A in As),
                J=[round(float(v), 5) for v in J / np.sum(Acone @ J) * 100])
Wv = np.array(cert[0]['W'], float)
cands = []
for Lp in itertools.product(range(-3, 4), repeat=6):
    Lp = np.array(Lp, float)
    if Lp.any() and np.allclose(Wv + np.einsum('ijk,i,j->k', T, Lp, Lp), 0): cands.append(Lp)
res['Lprime_exact_cancellation'] = len(cands)
out = []
for c in cert[:1]:
    Ls = [np.array(v, float) for v in c['L']]
    for Lp in cands:
        r = refine([Ls[0], Ls[1], Lp])
        if r: out.append(dict(Lprime=list(map(int, Lp)), quotient_index_Lprime=round(float(qindex(Lp)), 6), **r))
out.sort(key=lambda o: -o['margin'])
res['visible_L'] = cert[0]['L']
res['results_top'] = out[:8]
good = [o for o in out if o['margin'] > 1e-4 and o['resid'] < 1e-12]
res['five_brane_free_polystable'] = len(good)
res['best_margin'] = out[0]['margin'] if out else None
# the same for all 9 visible triples (symmetry class): count
cnt = 0
for c in cert[1:]:
    Ls = [np.array(v, float) for v in c['L']]
    ok = 0
    for Lp in cands:
        r = refine([Ls[0], Ls[1], Lp])
        if r and r['margin'] > 1e-4 and r['resid'] < 1e-12: ok += 1
    cnt += ok > 0
res['other_triples_with_a_good_hidden'] = cnt
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12883d_hidden_anomaly_free.json'), 'w'), indent=1)
