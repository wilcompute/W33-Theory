r"""Pass 12877c.
(2) Classical shadows for a ququart: ensembles (a) the 40 Witting bases (each used with equal weight), (b) the complete set of 5
    stabiliser MUBs of two qubits, (c) Haar (analytic).  Shadow rho_hat = (d+1)|k><k| - 1.  Exact single-shot variance of the
    fidelity estimator <psi|rho_hat|psi> for true state rho = |phi><phi|, averaged over random psi, phi (and for phi = psi).
(3) CKM in a sequential-rank model: Y_q = u u^T + eps_q a_q a_q^dag + eps_q^2 b_q b_q^dag with u shared and a_q, b_q random per
    sector; eps_q fixed from m2/m3; distribution of |V_ub|/|V_cb| and |V_us| (observed 0.090, 0.225).
(4) Rank-1 quantum 4-colouring with a symmetric ansatz psi_{v,c} = U g_c U^dag phi(v), {g_c} = the Klein group {I, XI, IX, XX}
    or the cyclic group Z4 = <diag(1,i,-1,-i)>; minimise sum_v sum_{c != c'} |<phi_v| U g_c^dag g_c' U^dag |phi_v>|^2 over U."""
import json, os, io, contextlib, itertools
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import expm
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = {}
V = [rays[r] / np.linalg.norm(rays[r]) for r in range(40)]
Wb = [sorted(b) for b in bases]
d = 4
rng = np.random.default_rng(128772)
cg = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
# MUBs: eigenbases of 5 commuting triples of two-qubit Paulis
I2 = np.eye(2); X = np.array([[0, 1], [1, 0]]); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1., -1])
P = {a + b: np.kron(m, n) for a, m in zip('IXYZ', (I2, X, Y, Z)) for b, n in zip('IXYZ', (I2, X, Y, Z))}
triples = [('ZI', 'IZ', 'ZZ'), ('XI', 'IX', 'XX'), ('YI', 'IY', 'YY'), ('XY', 'YZ', 'ZX'), ('XZ', 'YX', 'ZY')]
mubs = []
for t in triples:
    M = P[t[0]] + 2 * P[t[1]] + 4 * P[t[2]]
    _, vecs = np.linalg.eigh(M); mubs.append([vecs[:, k] for k in range(4)])
ok = all(abs(abs(np.vdot(a, b)) ** 2 - 0.25) < 1e-9 for i, j in itertools.combinations(range(5), 2) for a in mubs[i] for b in mubs[j])
res['mub_check'] = bool(ok)
ens = {'witting_40_bases': [[V[r] for r in b] for b in Wb], 'mub_5_bases': mubs}
def var_fid(basis_list, psi, phi):
    m = []
    for B in basis_list:
        for k in B:
            pk = abs(np.vdot(k, phi)) ** 2 / len(basis_list)
            est = (d + 1) * abs(np.vdot(k, psi)) ** 2 - 1
            m.append((pk, est))
    E = sum(p_ * e for p_, e in m); E2 = sum(p_ * e * e for p_, e in m)
    return E, E2 - E * E
out = {}
for name, B in ens.items():
    vs, vs_same, bias = [], [], []
    for _ in range(300):
        psi = cg(4); psi /= np.linalg.norm(psi); phi = cg(4); phi /= np.linalg.norm(phi)
        E, v = var_fid(B, psi, phi); vs.append(v); bias.append(abs(E - abs(np.vdot(psi, phi)) ** 2))
        E1, v1 = var_fid(B, psi, psi); vs_same.append(v1)
    out[name] = dict(mean_var_random=round(float(np.mean(vs)), 5), max_var_random=round(float(np.max(vs)), 5),
                     mean_var_fidelity1=round(float(np.mean(vs_same)), 5), max_var_fidelity1=round(float(np.max(vs_same)), 5),
                     max_bias=float(f'{max(bias):.2e}'))
# Haar analytic: for rho = |phi><phi|, Var = E[(d+1)^2 |<k|psi>|^4] - F^2 - ... compute numerically by sampling random bases
vs, vs1 = [], []
for _ in range(300):
    psi = cg(4); psi /= np.linalg.norm(psi); phi = cg(4); phi /= np.linalg.norm(phi)
    Bs = [list(np.linalg.qr(cg(4, 4))[0].T) for _ in range(400)]
    vs.append(var_fid(Bs, psi, phi)[1]); vs1.append(var_fid(Bs, psi, psi)[1])
out['haar_sampled'] = dict(mean_var_random=round(float(np.mean(vs)), 4), mean_var_fidelity1=round(float(np.mean(vs1)), 4))
res['shadow_fidelity_variance'] = out
# (3) CKM sequential rank
u = np.ones(3) / np.sqrt(3)
def unit(): x = cg(3); return x / np.linalg.norm(x)
def Yq(eps): a, b = unit(), unit(); return np.outer(u, u) + eps * np.outer(a, a.conj()) + eps ** 2 * np.outer(b, b.conj())
def med(eps):
    r = [np.linalg.svd(Yq(eps), compute_uv=False) for _ in range(2000)]
    return np.median([x[1] / x[0] for x in r])
def fit(t):
    lo, hi = 1e-4, 1.0
    for _ in range(30):
        mid = np.sqrt(lo * hi)
        if med(mid) < t: lo = mid
        else: hi = mid
    return np.sqrt(lo * hi)
eu, ed = fit(0.619 / 171.7), fit(0.055 / 2.89)
R, S = [], []
for _ in range(6000):
    Uu = np.linalg.svd(Yq(eu))[0]; Ud = np.linalg.svd(Yq(ed))[0]
    M = np.abs(Uu.conj().T @ Ud)[::-1, ::-1]
    R.append(M[0, 2] / M[1, 2]); S.append(M[0, 1])
R, S = np.log10(R), np.log10(S)
res['ckm_sequential_rank'] = dict(eps_up=round(float(eu), 4), eps_down=round(float(ed), 4),
                                  median_Vub_over_Vcb=round(float(10 ** np.median(R)), 3), pct_obs_ratio=round(float(np.mean(R < np.log10(0.090))), 3),
                                  median_Vus=round(float(10 ** np.median(S)), 3), pct_obs_Vus=round(float(np.mean(S < np.log10(0.225))), 3))
# (4) colouring ansatz
klein = [np.eye(4), P['XI'], P['IX'], P['XX']]
z4 = [np.diag([1, 1j, -1, -1j]) ** k for k in range(4)]
z4 = [np.linalg.matrix_power(np.diag([1, 1j, -1, -1j]), k) for k in range(4)]
def cost(x, group):
    H = x[:16].reshape(4, 4) + 1j * x[16:].reshape(4, 4); H = (H + H.conj().T) / 2
    U = expm(1j * H)
    tot = 0.0
    for v in V:
        w_ = U.conj().T @ v
        for a, b in itertools.combinations(range(4), 2):
            tot += abs(np.vdot(w_, group[a].conj().T @ group[b] @ w_)) ** 2
    return tot
col = {}
for name, grp in (('klein', klein), ('Z4', z4)):
    best = min((minimize(cost, rng.normal(size=32), args=(grp,), method='BFGS', options=dict(maxiter=300)) for _ in range(12)), key=lambda r: r.fun)
    col[name] = float(f'{best.fun:.3e}')
res['colouring_ansatz_residual'] = col
res['colouring_found'] = min(col.values()) < 1e-8
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12877c_shadows_ckm_colouring.json'), 'w'), indent=1)
