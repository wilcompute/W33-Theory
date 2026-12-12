r"""Pass 12900h -- the charged-lepton tree matrix is fixed by the down-quark Higgs vector: which family must carry the b quark?
Class B: down masses are monomial, m_{d_i} ~ y |h^d_{c_i}| (one Higgs-family component per generation, 12896a).  Charged leptons
(det L, same E6 cubic): Z_ab = y_abc h^d_c (zero diagonal, symmetric), plus the first-order diagonal d = eps C h^d_1 at (3,3)
(12898b: L3 L3 L1 <1_23>, Higgs in L_1).  With h^d hierarchical, Z has an exactly degenerate pair at ~ kappa m_b (kappa: lepton /
quark Kaehler ratio, row factors k_a).  Fit the GUT-scale lepton ratios for each of the 6 assignments of (m_d, m_s, m_b) to the
Higgs components (h_1, h_2, h_3), with O(1) couplings and row factors in [1/3, 3], free kappa and free eps*C/y in [0, 3].
Report chi2 and the needed kappa per assignment."""
import json, os, itertools
import numpy as np
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
md = np.array([5.5e-4, 1.1e-2, 1.0])              # m_d : m_s : m_b at ~1e16 GeV (approx)
lep = np.array([2.8e-4, 5.9e-2, 1.0])              # m_e : m_mu : m_tau
mtau_over_mb = 1.0                                  # ~1.0-1.7 at mu*; 1.0 used, varied below
def fit(assign, tb, seed=0):
    h = np.zeros(3); h[list(assign)] = md          # assign[i] = Higgs component carrying generation i (d, s, b)
    r = np.random.default_rng(seed)
    def lep_mat(x):
        y = np.exp(np.clip(x[0:3], -1.1, 1.1)) * np.exp(1j * x[3:6])       # y_{12(3)}, y_{13(2)}, y_{23(1)} (O(1))
        k = np.exp(np.clip(x[6:9], -1.1, 1.1))
        kap = np.exp(x[9]); dd = 3 * np.exp(-x[10] ** 2) * np.exp(1j * x[11])
        Z = np.zeros((3, 3), complex)
        Z[0, 1] = Z[1, 0] = y[0] * h[2]; Z[0, 2] = Z[2, 0] = y[1] * h[1]; Z[1, 2] = Z[2, 1] = y[2] * h[0]
        Z[2, 2] += dd * h[0]
        return kap * (k[:, None] * Z * k[None, :]), kap
    def res(x):
        M, kap = lep_mat(x); s = np.sort(np.linalg.svd(M, compute_uv=False))
        return np.concatenate([np.log(np.maximum(s, 1e-14) / (lep * tb)), [0.3 * np.log(kap)]])   # mild preference for kappa ~ 1
    best = None
    for t in range(60):
        sol = least_squares(res, r.normal(size=12), max_nfev=2000)
        if best is None or sol.cost < best.cost: best = sol
    rr = res(best.x); M, kap = lep_mat(best.x)
    return dict(chi2_masses=float(np.sum(rr[:3] ** 2)), kappa=float(kap), d_over_hb=float(3 * np.exp(-best.x[10] ** 2)),
                resid=[round(float(v), 3) for v in rr[:3]])
out = {}
for tb in (1.0, 1.5):
    for assign in itertools.permutations(range(3)):
        key = f'mtau/mb={tb}: d,s,b <- h{assign[0]+1},h{assign[1]+1},h{assign[2]+1}'
        out[key] = fit(assign, tb); print(key, out[key], flush=True)
out['reading'] = ('the b-quark Higgs component must be the one feeding the first-order tau entry (h_1) for the degenerate tree pair '
                  'to be split seesaw-like (m_tau ~ d, m_mu ~ kappa^2 m_b^2 / m_tau); compare chi2 and kappa across assignments')
json.dump(out, open(os.path.join(ROOT, 'data', 'explore_pass12900h_lepton_down_link.json'), 'w'), indent=1)
