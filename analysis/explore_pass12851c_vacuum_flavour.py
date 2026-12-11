r"""Pass 12851c -- flavour from the extremal Higgs directions of the topological Yukawa Y(h) = tau(3, 3', h).
On the 10-orbit (stabiliser S3) the spectrum is (1, 1/4, 1/4): the heavy state is an S3 singlet, the light pair an S3 doublet.
If two sectors (e.g. charged leptons and neutrinos, or up and down quarks) take their Higgs at two points h1, h2 of the
orbits, the mixing matrix U = V1^dagger V2 between their left eigenbases has one column fixed by the heavy (singlet) vectors:
|U_33|^2 = |u1 . u2|^2 and the rest of that row/column fixed up to the doublet rotation.  Enumerate all pairs in the 10-orbit
and the 5-orbit, list the possible fixed |overlaps|^2, and compare with measured PMNS / CKM magnitudes.
Also: the residual symmetry S3 acts on the 3 as 1 + 2 or 1' + 2 -- identify which (character of the S3 on the 3)."""
import json, os, itertools
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850_cup_trilinear.py')).read().split('# ---- the massless locus')[0]
src = src.replace("print(json.dumps(res, indent=1))", "").replace("json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12850_cup_trilinear.json'), 'w'), indent=1)", "")
exec(src)
R4 = {x: B4.T @ reps[x] @ B4 for x in A5}
R3 = {x: B3.T @ reps[x] @ B3 for x in A5}
sv = lambda h: np.linalg.svd(np.einsum('abc,c->ab', T334, h / np.linalg.norm(h)), compute_uv=False)
def find(f):
    best = None
    for t in range(80):
        r = minimize(lambda h: f(sv(h)), rng.normal(size=4), method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-14, maxiter=6000))
        if best is None or r.fun < best.fun: best = r
    return best.x / np.linalg.norm(best.x)
h10 = find(lambda s: s[1] / s[0]); h5 = find(lambda s: -s[2] / s[0])
def orbit(h):
    o = []
    for x in A5:
        g = R4[x] @ h
        if not any(min(np.linalg.norm(g - s), np.linalg.norm(g + s)) < 1e-5 for s in o): o.append(g)
    return o
O10, O5 = orbit(h10), orbit(h5)
def heavy_left(h):
    U, S_, Vh = np.linalg.svd(np.einsum('abc,c->ab', T334, h)); return U[:, 0], S_ / S_[0]
res = {'orbit_sizes': [len(O10), len(O5)]}
vals = set()
for a, b in itertools.combinations(range(len(O10)), 2):
    u1, _ = heavy_left(O10[a]); u2, _ = heavy_left(O10[b]); vals.add(round(float((u1 @ u2) ** 2), 6))
res['heavy_overlap_sq_10orbit_pairs'] = sorted(vals)
# S3 stabiliser of h10 acting on the 3: character
stab = [x for x in A5 if min(np.linalg.norm(R4[x] @ h10 - h10), np.linalg.norm(R4[x] @ h10 + h10)) < 1e-6]
res['stabiliser_order'] = len(stab)
res['stabiliser_traces_on_3'] = sorted(round(float(np.trace(R3[x])), 4) for x in stab)
res['stabiliser_fixes_h_or_flips'] = sorted({int(np.sign(h10 @ (R4[x] @ h10))) for x in stab})
# heavy vector of h10: is it the S3-invariant axis of the 3?  (fixed by the rotation subgroup, eigenvalue +-1 under flips)
u, s_ = heavy_left(h10)
res['heavy_vector_is_S3_eigen'] = bool(all(abs(abs(u @ (R3[x] @ u)) - 1) < 1e-6 for x in stab))
# icosahedral meaning: angle of heavy vector with the six 5-fold axes / ten 3-fold axes / fifteen 2-fold axes in the 3
axes = {}
for x in A5:
    w, v = np.linalg.eig(R3[x]); k = np.argmin(np.abs(w - 1)); ax = np.real(v[:, k]); ax /= np.linalg.norm(ax)
    o = 1; Y = R3[x]
    while not np.allclose(Y, np.eye(3), atol=1e-8): Y = Y @ R3[x]; o += 1
    if o > 1: axes.setdefault(o, [])
    if o > 1 and not any(abs(abs(ax @ a2) - 1) < 1e-6 for a2 in axes[o]): axes[o].append(ax)
res['axis_counts'] = {str(k): len(v) for k, v in axes.items()}
res['heavy_vector_is_axis_of_order'] = [k for k, v in axes.items() if any(abs(abs(u @ a) - 1) < 1e-6 for a in v)]
# mixing between a 10-orbit Higgs (heavy = 3-fold axis?) and a 5-orbit Higgs (degenerate) is undefined; between two 10-orbit Higgs:
# the predicted fixed |U_i3|^2 values -> compare with data
pmns = {'|Ue3|^2': 0.0220, '|Ue1|^2': 0.678, '|Ue2|^2': 0.300, '|Umu3|^2': 0.561 * 0.978, '|Utau3|^2': 0.439 * 0.978}
ckm = {'|Vtb|^2': 0.9983, '|Vus|^2': 0.0504, '|Vcb|^2': 0.00168}
res['data_reference'] = dict(PMNS=pmns, CKM=ckm)
res['prediction'] = 'one fixed |U|^2 entry from {0, 1/5, 1, ...} set above; the doublet block is undetermined by symmetry'
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12851c_vacuum_flavour.json'), 'w'), indent=1)
