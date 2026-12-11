r"""Pass 12867a.
(1) Eight-point actions of the two order-48 groups: the parallel D4 group acts on its eight compatible embeddings with stabiliser
    C6 (commit 0018ed9be); GL(2,3) (the W(3,3) point / tetracode group) acts on the 8 non-zero vectors of p^perp/p (= the 8
    non-zero tetracode words): stabiliser structure.
(2) Lepton outlier with triality structure: generations = the 3 lines of a tritangent plane, permuted by S3.  The S3-invariant
    rank-one point is u = (1,1,1)/sqrt3 (democracy).  Corrections: (a) generic, (b) first order only in the S3 doublet
    (traceless diagonal + matching off-diagonal doublet), second order generic.  Distribution of c = m1 m3 / m2^2.
(4) D4 root subsystems of E6: count them (expected 45 = tritangent planes, each the orthogonal complement of a plane's lines).
(5) Georgi-Jarlskog: if leptons and down quarks share a rank-one-plus-corrections Yukawa with Clebsch 3 on the second
    generation (m_mu = 3 m_s, m_e = m_d / 3, m_tau = m_b) then c_lepton = c_down / 27.  Compare at M_Z and (approximately) at
    the GUT scale (MSSM, tan beta = 10; Xing, Zhang, Zhou, arXiv:0712.1419)."""
import json, os, io, contextlib, itertools
import numpy as np
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
rng = np.random.default_rng(128671)
# (1)
GL = [np.array(m).reshape(2, 2) for m in itertools.product(range(3), repeat=4) if round(np.linalg.det(np.array(m).reshape(2, 2))) % 3]
v0 = np.array([1, 0])
stab = [g for g in GL if np.array_equal((g @ v0) % 3, v0)]
def order(Mx):
    k, X = 1, Mx % 3
    while not np.array_equal(X, np.eye(2, dtype=int)): X = (X @ Mx) % 3; k += 1
    return k
res['GL23_orbit_on_nonzero_vectors'] = len({tuple((g @ v0) % 3) for g in GL})
res['GL23_vector_stabiliser_order'] = len(stab)
res['GL23_vector_stabiliser_is_cyclic'] = any(order(g) == len(stab) for g in stab)
res['GL23_vector_stabiliser_element_orders'] = dict(sorted(Counter(order(g) for g in stab).items()))
res['GL23_subgroups_of_order6_cyclic_exist'] = any(order(g) == 6 for g in GL)
# (2)
def cval(Y):
    s = np.linalg.svd(Y, compute_uv=False); return s[2] * s[0] / s[1] ** 2
cg = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
u = np.ones(3) / np.sqrt(3)
# S3 doublet directions in symmetric 3x3 matrices: diagonal traceless (2-dim) and off-diagonal traceless pattern (2-dim)
D1, D2 = np.diag([1, -1, 0]) / np.sqrt(2), np.diag([1, 1, -2]) / np.sqrt(6)
O = lambda a, b, c: np.array([[0, c, b], [c, 0, a], [b, a, 0]], float)
O1, O2 = O(1, -1, 0) / 2, O(1, 1, -2) / np.sqrt(12)
out = {}
for eps in (0.1, 0.2):
    for kind in ('generic', 'doublet'):
        cs = []
        for _ in range(20000):
            if kind == 'generic':
                A = cg(3, 3) / np.sqrt(2)
            else:
                a = cg(4) / np.sqrt(2); A = a[0] * D1 + a[1] * D2 + a[2] * O1 + a[3] * O2
            Y = np.outer(u, u) + eps * A + eps ** 2 * cg(3, 3) / np.sqrt(2)
            cs.append(cval(Y))
        lc = np.log10(cs)
        out[f'{kind}_eps{eps}'] = dict(median=round(float(10 ** np.median(lc)), 3), q05=round(float(10 ** np.quantile(lc, 0.05)), 3),
                                       q95=round(float(10 ** np.quantile(lc, 0.95)), 3), frac_below_lepton=round(float(np.mean(lc < np.log10(0.081))), 4))
res['c_distributions'] = out
# (4) D4 subsystems of E6
_keep = dict(res)
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, 'explore_pass12848e_A5_27lines.py')).read().split("res['A5_classes'] = out")[0])
res = _keep
R = [np.array(r) for r in roots]
ipr = lambda a, b: int(a @ A @ b)
def closure(simple):
    refl = lambda r, v: v - ipr(v, r) * r
    S = {tuple(x) for s in simple for x in (s, -s)}; fr = list(S)
    while fr:
        nx_ = []
        for v in fr:
            for s in simple:
                w = tuple(refl(s, np.array(v)))
                if w not in S: S.add(w); nx_.append(w)
        fr = nx_
    return frozenset(S)
subs = set()
for c in R:
    nb = [a for a in R if ipr(a, c) == -1]
    for a, b, d in itertools.combinations(nb, 3):
        if ipr(a, b) == 0 and ipr(a, d) == 0 and ipr(b, d) == 0:
            subs.add(closure([c, a, b, d]))
res['D4_subsystems_in_E6'] = len(subs)
res['all_have_24_roots'] = all(len(s) == 24 for s in subs)
Ainv_ = np.linalg.inv(A.astype(float))
meet = lambda i, j: i != j and abs(float(np.array(wts[i]) @ Ainv_ @ np.array(wts[j])) + 2 / 3) < 1e-6
planes = [t for t in itertools.combinations(range(27), 3) if meet(t[0], t[1]) and meet(t[0], t[2]) and meet(t[1], t[2])]
from_planes = {frozenset(tuple(r) for r in R if all(int(np.array(wts[i]) @ r) == 0 for i in p)) for p in planes}
from_planes = {frozenset(x for r in s for x in (r,)) for s in from_planes}
res['planes_give_distinct_D4s'] = len(from_planes)
res['bijection_planes_D4s'] = from_planes == subs
# (5) Georgi-Jarlskog
MZ = {'d': (2.90e-3, 0.055, 2.89), 'l': (0.487e-3, 0.1027, 1.746)}
GUT = {'d': (0.94e-3, 0.0186, 1.00), 'l': (0.3585e-3, 0.07567, 1.2922)}   # approximate GUT-scale values (MSSM, tan beta = 10)
gj = {}
for name, tab in (('MZ', MZ), ('GUT_approx', GUT)):
    cd = tab['d'][0] * tab['d'][2] / tab['d'][1] ** 2; cl = tab['l'][0] * tab['l'][2] / tab['l'][1] ** 2
    gj[name] = dict(c_down=round(cd, 3), c_lepton=round(cl, 4), GJ_prediction_c_down_over_27=round(cd / 27, 4),
                    observed_ratio_cd_over_cl=round(cd / cl, 1), m_mu_over_m_s=round(tab['l'][1] / tab['d'][1], 2),
                    m_e_over_m_d=round(tab['l'][0] / tab['d'][0], 3), m_tau_over_m_b=round(tab['l'][2] / tab['d'][2], 3))
res['georgi_jarlskog'] = gj
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12867a_triality_leptons_d4count.json'), 'w'), indent=1)
