r"""Pass 12869b -- self-diagnosing reconstruction.  Static miscalibration eps = 0.2 defeats decoding (pass 12868b) because the
sign errors are systematic.  After a failed soft decode, count for every Witting state the unsatisfied triangle equations it
takes part in (its 'syndrome load').  Test: does the load identify the worst-calibrated elements (true per-state error norm
||U_prep - 1|| + ||U_post - 1|| + ||V_refl - 1||)?  Then re-tune the k most-loaded states (set their errors to zero),
re-measure only the triangles that involve them, and decode again."""
import json, os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12867b_soft_decoder.py')).read().split('\nrows = []\nfor drift')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = {}
def run_counts(prep, post, refl, vis, N, subset=None, old=None):
    d = old.copy() if old is not None else np.zeros(len(tris))
    for t, (a, b, c) in enumerate(tris):
        if subset is not None and t not in subset: continue
        pa, pc, Vb = prep[a] @ Vr[a], post[c] @ Vr[c], refl[b]
        Rb = Vb @ (np.eye(4) - 2 * np.outer(Vr[b], Vr[b].conj())) @ Vb.conj().T
        a0, a1 = np.vdot(pc, pa), np.vdot(pc, Rb @ pa)
        base = (abs(a0) ** 2 + abs(a1) ** 2) / 4; inter = vis * np.real(np.conj(a0) * (-1j) * a1) / 2
        pp, pm = max(base + inter, 0), max(base - inter, 0)
        n = rng.multinomial(N, [pp, pm, max(0, 1 - pp - pm)]); d[t] = n[0] - n[1]
    return d
def soft_decode(d, vis):
    b = np.clip(bias_cls * vis, 1e-3, 0.999)
    llr = np.minimum(np.abs(d) * np.log((1 + b) / (1 - b)), np.log(0.92 / 0.08))
    yb = sgn_to_bit(np.where(d == 0, 1, d))
    return bp_soft(np.where(d == 0, 0.0, llr) * (1 - 2 * yb.astype(float))), yb
eps, vis, N, K = 0.2, 1.0, 40, 8
stats = []
for trial in range(10):
    prep = [ru(eps) for _ in range(40)]; post = [ru(eps) for _ in range(40)]; refl = [ru(eps) for _ in range(40)]
    err = np.array([np.linalg.norm(prep[k] - np.eye(4)) + np.linalg.norm(post[k] - np.eye(4)) + np.linalg.norm(refl[k] - np.eye(4)) for k in range(40)])
    d = run_counts(prep, post, refl, vis, N)
    x, yb = soft_decode(d, vis)
    first = bool(success(x))
    unsat = (x[A[:, 0]] ^ x[A[:, 1]] ^ x[A[:, 2]] ^ yb).astype(bool)
    load = np.zeros(40)
    for t in np.nonzero(unsat)[0]:
        for v in tris[t]: load[v] += 1
    rho = float(np.corrcoef(np.argsort(np.argsort(load)), np.argsort(np.argsort(err)))[0, 1])
    worst_true = set(np.argsort(-err)[:K]); flagged = list(np.argsort(-load)[:K])
    overlap = len(worst_true & set(flagged))
    for k in flagged: prep[k] = np.eye(4); post[k] = np.eye(4); refl[k] = np.eye(4)
    subset = {t for t, tri in enumerate(tris) if set(tri) & set(flagged)}
    d2 = run_counts(prep, post, refl, vis, N, subset=subset, old=d)
    x2, _ = soft_decode(d2, vis)
    stats.append(dict(first_pass=first, spearman_load_vs_error=round(rho, 3), flagged_in_true_worst8=overlap,
                      remeasured_triangles=len(subset), second_pass=bool(success(x2))))
res['eps'] = eps; res['visibility'] = vis; res['photons_per_triangle'] = N; res['retuned_states'] = K
res['trials'] = stats
res['first_pass_success'] = sum(s['first_pass'] for s in stats) / len(stats)
res['second_pass_success'] = sum(s['second_pass'] for s in stats) / len(stats)
res['mean_spearman'] = round(float(np.mean([s['spearman_load_vs_error'] for s in stats])), 3)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12869b_syndrome_calibration.json'), 'w'), indent=1)
