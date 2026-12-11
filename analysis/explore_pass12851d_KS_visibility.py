r"""Pass 12851d -- noise robustness of the 81 minimal Kochen-Specker sets (coordinate planes of the family torus minus a point).
For each set: its rays (union of the 8 bases), orthogonality graph, independence number alpha (noncontextual bound of the
witness W = sum_r P_r with exclusivity), quantum values lambda_min(W) (state-independent) and lambda_max(W) (best state).
White-noise / detector-noise model P_r -> eta P_r + (1 - eta) I/4: critical eta_c = (alpha - n/4) / (lambda - n/4).
Also an optimised weighted witness W_w = sum w_r P_r (w >= 0): maximise lambda_min(W_w) - alpha_w by random search + LP for
alpha_w, reporting the best state-independent margin.  Symmetry: all 81 sets should be equivalent (single value)."""
import json, os, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
exec(src)
Proj = [np.outer(v, v.conj()) for v in rays]
mins = [sorted(c) for c in cands if not colourable(sorted(c))]
assert len(mins) == 81
def alpha_w(nodes, w):
    idx = {v: i for i, v in enumerate(nodes)}
    pairs = [(idx[u], idx[v]) for u, v in itertools.combinations(nodes, 2) if adj[u, v]]
    A = np.zeros((len(pairs), len(nodes)))
    for r, (a, b) in enumerate(pairs): A[r, a] = A[r, b] = 1
    sol = milp(-np.array(w), constraints=LinearConstraint(A, -np.inf, 1), integrality=np.ones(len(nodes)), bounds=Bounds(0, 1))
    return -sol.fun
rows = []
for c in mins:
    nodes = sorted({r for t in c for r in bt[t]})
    n = len(nodes); W = sum(Proj[r] for r in nodes)
    ev = np.linalg.eigvalsh(W); a = alpha_w(nodes, np.ones(n))
    lmin, lmax = float(ev[0]), float(ev[-1])
    flat = abs(lmax - lmin) < 1e-9
    eta_si = None if flat or lmin <= a else (a - n / 4) / (lmin - n / 4)
    eta_sd = None if flat or lmax <= a else (a - n / 4) / (lmax - n / 4)
    rows.append(dict(rays=n, alpha=round(a, 6), lambda_min=round(lmin, 6), lambda_max=round(lmax, 6),
                     eta_state_independent=None if eta_si is None else round(eta_si, 6),
                     eta_best_state=None if eta_sd is None else round(eta_sd, 6), W_proportional_to_identity=bool(flat),
                     noise_proof_violation=bool(flat and n / 4 > a)))
res = {'sets': len(rows), 'distinct_profiles': [dict(t) for t in {tuple(sorted(r.items())) for r in rows}]}
# weighted optimisation on one representative
c = mins[0]; nodes = sorted({r for t in c for r in bt[t]}); n = len(nodes)
rng = np.random.default_rng(2)
best = None
for t in range(400):
    w = rng.uniform(0.2, 1.0, n) if t else np.ones(n)
    W = sum(w[i] * Proj[nodes[i]] for i in range(n)); lmin = float(np.linalg.eigvalsh(W)[0]); a = alpha_w(nodes, w)
    margin = (lmin - a) / w.sum()
    if best is None or margin > best[0]: best = (margin, lmin, a, w.sum(), w)
res['weighted_best_state_independent_margin_per_unit_weight'] = round(best[0], 6)
res['weighted_best'] = dict(lambda_min=round(best[1], 6), alpha_w=round(best[2], 6), total_weight=round(best[3], 6),
                            eta_c=round((best[2] - best[3] / 4) / (best[1] - best[3] / 4), 6) if best[1] > best[2] and abs(best[1] - best[3] / 4) > 1e-9 else None)
res['protocol'] = ('prepare any ququart state; measure the 8 bases of one coordinate plane minus a point (each a 4-outcome '
                   'projective measurement in the Witting basis D_t B0); estimate sum_r <P_r> over the distinct rays; '
                   'violation of the noncontextual bound alpha certifies contextuality of the family plane')
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12851d_KS_visibility.json'), 'w'), indent=1)
# exclusivity contexts: orthogonal ray pairs in different chosen bases lie on a unique W(3,3) line (basis) outside the set
extra = []
for c in mins:
    chosen = {bt[t] for t in c}; nodes = sorted({r for b in chosen for r in b})
    need = set()
    for u, v in itertools.combinations(nodes, 2):
        if adj[u, v] and not any(u in b and v in b for b in chosen):
            line = next(frozenset(b) for b in bases if u in b and v in b)
            need.add(line)
    extra.append(len(need))
res['cross_basis_orthogonal_pairs_extra_bases'] = sorted(set(extra))
res['extra_bases_meet_L'] = None
c = mins[0]; chosen = {bt[t] for t in c}; nodes = sorted({r for b in chosen for r in b}); need = set()
for u, v in itertools.combinations(nodes, 2):
    if adj[u, v] and not any(u in b and v in b for b in chosen):
        need.add(next(frozenset(b) for b in bases if u in b and v in b))
res['extra_bases_meet_L'] = sum(1 for b in need if b & frozenset(range(4)))
res['extra_bases_in_torus'] = sum(1 for b in need if frozenset(b) in set(disj))
res['protocol'] = ('8 disjoint Witting bases of a coordinate plane minus a point give sum_r <P_r> = 8 identically; contextuality '
                   'is certified only together with the exclusivity of cross-basis orthogonal pairs, which requires measuring '
                   '%d further bases (sequential compatible measurements); the full test uses %d bases' % (len(need), 8 + len(need)))
print(json.dumps({k: res[k] for k in ['cross_basis_orthogonal_pairs_extra_bases', 'extra_bases_meet_L', 'extra_bases_in_torus', 'protocol']}, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12851d_KS_visibility.json'), 'w'), indent=1)
