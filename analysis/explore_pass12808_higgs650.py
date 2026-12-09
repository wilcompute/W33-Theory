r"""Pass 12808 (2): is the trinification-selecting Landau potential the zero-weight sector of the E6 650 Higgs?
27 x 27bar = 1 + 78 + 650: the 27 zero weights of 27 x 27bar (w - w) carry the permutation action of W(E6) on the 27 weights;
removing the singlet (constant) and the 6 Cartan directions of the 78 (linear functions w -> <w, h>) leaves the 20 zero weights of the 650.
Tests: (a) for each trinification p, the W(A2^3)-invariant subspace of the 20; (b) maximisers of F(f) = sum_w f(w)^4 on the unit sphere of the
20 -- do they coincide with trinification-invariant directions (40 of them, up to sign)?
usage: py -3 analysis/explore_pass12808_higgs650.py"""
import itertools, json, os, importlib.util, io, contextlib
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location("mat", os.path.join(HERE, "explore_pass12806_e6_matter.py")); mat = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(mat)
weights, roots, G, triples, rootsets, A2s, ip, key = mat.weights, mat.roots, mat.G, mat.triples, mat.rootsets, mat.A2s, mat.ip, mat.key
W = np.array(weights)                                     # 27 x 6 (root coordinates)
wkey = {tuple(np.round(w, 4)): i for i, w in enumerate(W)}
def refl_perm(a):
    return [wkey[tuple(np.round(w - (w @ G @ a) * a, 4))] for w in W]
# 20-dim space: orthogonal complement of constants and linear functions in R^27
lin = np.column_stack([np.ones(27)] + [W @ G[:, k] for k in range(6)])
Qf, _ = np.linalg.qr(lin); P20 = np.eye(27) - Qf @ Qf.T
ev, U = np.linalg.eigh(P20); B = U[:, ev > 0.5]; assert B.shape[1] == 20
# (a) trinification-invariant directions
inv_dirs = []; inv_dims = []
for t in range(len(triples)):
    perms = [refl_perm(roots[i]) for i in rootsets[t]]
    # projector onto vectors in the 20 invariant under the reflections: solve (Pi - 1) B c = 0
    M = np.vstack([(np.eye(27)[pp] - np.eye(27)) @ B for pp in perms])
    _, sv, Vt = np.linalg.svd(M); null = Vt[np.sum(sv > 1e-8):].T
    inv_dims.append(null.shape[1])
    for k in range(null.shape[1]): inv_dirs.append((t, B @ null[:, k]))
# (b) quartic maximisers in the 20
rng = np.random.default_rng(3); best = []
for _ in range(80):
    f = lambda c: -np.sum((B @ (c / np.linalg.norm(c))) ** 4)
    r = minimize(f, rng.normal(size=20), method="BFGS"); v = B @ (r.x / np.linalg.norm(r.x)); best.append((-r.fun, v))
Fmax = max(b[0] for b in best); tops = [b[1] for b in best if b[0] > Fmax - 1e-6]
def best_overlap(v):
    o = 0; tbest = None
    for t, d in inv_dirs:
        d = d / np.linalg.norm(d); x = abs(d @ v)
        if x > o: o, tbest = x, t
    return o, tbest
ov = [best_overlap(v) for v in tops]
# weight-structure of the maximiser: values of f on the 27 weights
vals = np.round(np.sort(tops[0] / np.max(np.abs(tops[0]))), 3)
out = dict(dim_650_zero_weight=20, trinification_invariant_dims=sorted(set(inv_dims)), F_max=float(Fmax), n_restarts_at_max=len(tops),
           min_overlap_of_maximisers_with_trinification_directions=float(min(o for o, _ in ov)), distinct_trinifications_hit=len({t for _, t in ov}),
           maximiser_value_pattern=sorted(set(vals.tolist())))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12808_higgs650.json"), "w"), indent=1)
print(out)
# ---- proper subspace overlaps and alternative invariants (cubic, negative quartic)
subs = {}
for t, d in inv_dirs: subs.setdefault(t, []).append(d)
Pt = {t: (lambda Q: Q @ Q.T)(np.linalg.qr(np.column_stack(v))[0]) for t, v in subs.items()}
def tri_overlap(v):
    v = v / np.linalg.norm(v); return max(float(np.linalg.norm(Pt[t] @ v)) for t in Pt)
def extremise(fun, n=80):
    res = []
    for _ in range(n):
        r = minimize(lambda c: fun(B @ (c / np.linalg.norm(c))), rng.normal(size=20), method="BFGS"); res.append((r.fun, B @ (r.x / np.linalg.norm(r.x))))
    fmin = min(x[0] for x in res); tops = [x[1] for x in res if x[0] < fmin + 1e-6]
    return float(fmin), [tri_overlap(v) for v in tops]
cases = {"max sum f^4": lambda v: -np.sum(v ** 4), "min sum f^4": lambda v: np.sum(v ** 4), "max sum f^3": lambda v: -np.sum(v ** 3), "min sum f^3": lambda v: np.sum(v ** 3)}
alt = {}
for nm, fn in cases.items():
    fm, ovs = extremise(fn); alt[nm] = dict(extremum=fm, min_trinification_overlap=min(ovs), max_trinification_overlap=max(ovs))
    print("%-12s extremum %.5f  trinification-subspace overlap of extremisers: %.4f - %.4f" % (nm, fm, min(ovs), max(ovs)))
out["invariant_extremisers"] = alt
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12808_higgs650.json"), "w"), indent=1)
# ---- Landau phase scan V = -|f|^2 + a sum f^3 + b sum f^4 on the 20 (unconstrained)
# reference directions: SO(10)xU(1) = single-weight projections; SU(6)xSU(2) = invariant subspaces under reflections of A5xA1 (root pair)
so10 = [B @ (B.T @ np.eye(27)[w]) for w in range(27)]
def sub_overlap(v, basis_list):
    v = v / np.linalg.norm(v); return max(abs(b @ v) / np.linalg.norm(b) for b in basis_list)
su6 = []
for i in range(72):
    beta = roots[i]
    if i > key[tuple(-beta)]: continue
    perp = [j for j in range(72) if round(ip(roots[j], beta)) == 0] + [i]
    M = np.vstack([(np.eye(27)[refl_perm(roots[j])] - np.eye(27)) @ B for j in perp])
    _, sv, Vt = np.linalg.svd(M); null = Vt[np.sum(sv > 1e-8):].T
    for k in range(null.shape[1]): su6.append(B @ null[:, k])
phase = []
for a in (-1.5, -1.0, -0.5, -0.2, 0.0, 0.2, 0.5, 1.0, 1.5):
    for bq in (0.25, 0.5, 1.0, 2.0, 4.0):
        Vf = lambda c: -np.sum((B @ c) ** 2) + a * np.sum((B @ c) ** 3) + bq * np.sum((B @ c) ** 4)
        res = [minimize(Vf, rng.normal(size=20) * 0.5, method="BFGS") for _ in range(30)]
        r = min(res, key=lambda x: x.fun); v = B @ r.x
        ot = tri_overlap(v) if np.linalg.norm(v) > 1e-6 else 0; os10 = sub_overlap(v, so10); os6 = sub_overlap(v, su6) if su6 else 0
        kind = "trinification" if ot > 0.999 else "SO(10)xU(1)" if os10 > 0.999 else "SU(6)xSU(2)" if os6 > 0.999 else "other"
        phase.append(dict(a=a, b=bq, V=float(r.fun), overlap_tri=float(ot), overlap_so10=float(os10), overlap_su6=float(os6), phase=kind))
out["landau_phase_scan"] = phase; out["n_su6_invariant_dirs"] = len(su6)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12808_higgs650.json"), "w"), indent=1)
from collections import Counter
print("phase counts:", Counter(p_["phase"] for p_ in phase))
for p_ in phase:
    if p_["phase"] == "trinification": print("  trinification phase at a=%.1f b=%.2f (overlap %.4f)" % (p_["a"], p_["b"], p_["overlap_tri"]))
print("sample:", [(p_["a"], p_["b"], p_["phase"], round(p_["overlap_tri"], 3), round(p_["overlap_so10"], 3), round(p_["overlap_su6"], 3)) for p_ in phase[::5]])
# ---- the E6 cubic (triad) invariant: triples of weights summing to zero
triads = [t for t in itertools.combinations(range(27), 3) if np.allclose(W[t[0]] + W[t[1]] + W[t[2]], 0, atol=1e-4)]
def T3(v): return sum(v[i] * v[j] * v[k] for i, j, k in triads)
phase2 = []
for a in (-2.0, -1.0, -0.5, 0.5, 1.0, 2.0):
    for bq in (0.25, 1.0, 4.0):
        for cq in (0.0, 1.0):
            Vf = lambda c: -np.sum((B @ c) ** 2) + a * T3(B @ c) + bq * np.sum((B @ c) ** 2) ** 2 + cq * np.sum((B @ c) ** 4)
            res = [minimize(Vf, rng.normal(size=20) * 0.5, method="BFGS") for _ in range(20)]
            r = min(res, key=lambda x: x.fun); v = B @ r.x
            ot = tri_overlap(v); os10 = sub_overlap(v, so10); os6 = sub_overlap(v, su6)
            kind = "trinification" if ot > 0.999 else "SO(10)xU(1)" if os10 > 0.999 else "SU(6)xSU(2)" if os6 > 0.999 else "other"
            phase2.append(dict(a=a, b=bq, c=cq, overlap_tri=float(ot), overlap_so10=float(os10), overlap_su6=float(os6), phase=kind))
out["n_triads"] = len(triads); out["landau_triad_scan"] = phase2
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12808_higgs650.json"), "w"), indent=1)
from collections import Counter
print("triads:", len(triads), " phases with the E6 cubic:", Counter(p_["phase"] for p_ in phase2))
print([(p_["a"], p_["b"], p_["c"], p_["phase"], round(p_["overlap_tri"], 4)) for p_ in phase2])
