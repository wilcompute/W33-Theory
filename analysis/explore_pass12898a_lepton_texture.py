r"""Pass 12898a (step 4) -- class-B charged-lepton masses from the single LLL coupling.
M_e = y D Z(v) D, Z(v) = [[0,v3,v2],[v3,0,v1],[v2,v1,0]] (zero diagonal, symmetric), D = diag of the L-block Kaehler factors^-1/2.
(1) Real VEVs: D Z D is real symmetric with zero trace, so its eigenvalues sum to zero and the masses obey m3 = m1 + m2 (the largest
    equals the sum of the other two), for ANY Kaehler factors: impossible for e, mu, tau (1.777 vs 0.106 + 0.0005).
(2) Complex VEVs (CP phases): fit the singular values to m_e : m_mu : m_tau (MSbar-like at M_Z: 0.4866, 102.72, 1746.2 MeV) with
    D = 1 and with D free; record the needed phases.  The test of (1) is exact; (2) is numerical."""
import json, os
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
target = np.array([0.4866, 102.72, 1746.2]); target = target / target[2]
def Z(v): return np.array([[0, v[2], v[1]], [v[2], 0, v[0]], [v[1], v[0], 0]])
rng = np.random.default_rng(12898)
# (1) real VEVs, random Kaehler: check m3 = m1 + m2 identity
dev = []
for _ in range(2000):
    v = rng.normal(size=3); D = np.diag(np.exp(rng.normal(size=3)))
    sv = np.sort(np.linalg.svd(D @ Z(v) @ D, compute_uv=False))
    dev.append(abs(sv[2] - sv[0] - sv[1]) / sv[2])
res = dict(real_vevs_sum_rule_max_dev=float(max(dev)), real_vevs_sum_rule='m3 = m1 + m2 exactly (zero trace)')
def fit(with_D):
    best = None
    for s in range(200):
        x0 = rng.normal(size=6 + (3 if with_D else 0))
        def f(x):
            v = x[:3] * np.exp(1j * x[3:6]); D = np.diag(np.exp(x[6:9])) if with_D else np.eye(3)
            sv = np.sort(np.linalg.svd(D @ Z(v) @ D, compute_uv=False)); sv = sv / sv[2]
            return float(np.sum((np.log(sv[:2] + 1e-300) - np.log(target[:2])) ** 2))
        r = minimize(f, x0, method='Nelder-Mead', options=dict(maxiter=20000, xatol=1e-12, fatol=1e-16))
        if best is None or r.fun < best.fun: best = r
    x = best.x; v = x[:3] * np.exp(1j * x[3:6])
    return dict(chi=float(best.fun), success=bool(best.fun < 1e-10), phases_deg=[round(float(np.degrees(p)) % 360, 2) for p in x[3:6]],
                abs_v_ratio=[round(float(a), 5) for a in np.abs(x[:3]) / np.abs(x[:3]).max()], D=[round(float(np.exp(d)), 4) for d in x[6:9]] if with_D else None)
res['complex_vevs_no_kaehler'] = fit(False)
res['complex_vevs_with_kaehler'] = fit(True)
# CP-odd content: the rephasing invariant arg(v1 v2 v3) is the only phase of Z(v) up to field rephasing
v = np.array(res['complex_vevs_no_kaehler']['abs_v_ratio']) * np.exp(1j * np.radians(res['complex_vevs_no_kaehler']['phases_deg']))
res['invariant_phase_deg'] = round(float(np.degrees(np.angle(np.prod(v)))) % 360, 2)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12898a_lepton_texture.json'), 'w'), indent=1)
# ---- the obstruction: zero-diagonal complex symmetric => sigma3 <= sigma1 + sigma2 ----
# Takagi M = U S U^T with zero diagonal: sum_k U_ik^2 s_k = 0 for every i => |U_i3|^2 s3 <= |U_i1|^2 s1 + |U_i2|^2 s2; sum over i.
worst = 0.0
for _ in range(20000):
    v = rng.normal(size=3) + 1j * rng.normal(size=3); D = np.diag(np.exp(2 * rng.normal(size=3)))
    sv = np.sort(np.linalg.svd(D @ Z(v) @ D, compute_uv=False))
    worst = max(worst, (sv[2] - sv[0] - sv[1]) / sv[2])
res['triangle_inequality_max_violation'] = float(worst)
res['lepton_violation'] = float((1746.2 - 102.72 - 0.4866) / 1746.2)
res['theorem'] = ('for any complex symmetric zero-diagonal 3x3 matrix (any VEVs, phases, Kaehler factors) the singular values obey '
                  'sigma3 <= sigma1 + sigma2; leptons violate it by 94%, so the tree-level class-B LLL texture is excluded and the '
                  'tau mass must come from first-order (singlet) diagonal entries')
print(json.dumps({k: res[k] for k in ('triangle_inequality_max_violation', 'lepton_violation', 'theorem')}, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12898a_lepton_texture.json'), 'w'), indent=1)
