r"""Pass 12879b.
(2) Hankel point + a generic first-order off-Hankel deformation (the Tian-Yau mechanism): Y_q = Hankel(v_q) at eps = 1 - delta_q,
    plus t_q B_q with B_q generic (unit Frobenius norm times the top mass).  Grid over (delta_d, t_d) with up aligned; medians of
    |V_us|, |V_cb|, |V_ub|.
(3) Heralded strange states: prepare a Witting state a non-orthogonal to p, measure {|p><p|, 1 - |p><p|}; outcome 'not p'
    (probability 2/3) leaves the projected state, a strange state of the qutrit p^perp.  With unitary miscalibration e^{i eps H}
    on the preparation, fidelity of the heralded state with the ideal strange state (average over H).
(II) The Witting Kochen-Specker pseudo-telepathy game (Renner-Wolf type): Alice gets a basis C (one of 40), outputs one vertex
    x in C; Bob gets a vertex v in C, outputs a bit; win iff [v = x] == bit.  With a maximally entangled pair of ququarts the
    quantum value is 1.  Classical value = max over Bob's function f: V -> {0,1} of the average over (C, v) of Alice's best
    response; exact by integer linear programming."""
import json, os, io, contextlib, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.linalg import expm
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
rng = np.random.default_rng(128791)
w = np.exp(2j * np.pi / 3)
cg = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
def Ymat(v, eps):
    v0, v1, v2 = v
    return np.array([[v0, eps * v2, eps * v1], [eps * v2, v1, eps * v0], [eps * v1, eps * v0, v2]], complex)
def v_from_masses(m):
    fh = np.array(m) * np.exp(2j * np.pi * rng.random(3))
    f = np.array([sum(fh[k] * w ** (-k * s) for k in range(3)) / 3 for s in range(3)])
    return np.array([f[(-s) % 3] for s in range(3)])
mu = np.array([1.27e-3, 0.619, 171.7]); md = np.array([2.90e-3, 0.055, 2.89])
obs = np.array([0.2250, 0.0410, 0.00369])
def ckm(dd, td, n=1200):
    out = []
    for _ in range(n):
        Yu = Ymat(v_from_masses(mu), 1.0)
        B = cg(3, 3); B = B / np.linalg.norm(B) * md[2]
        Yd = Ymat(v_from_masses(md), 1 - dd) + td * B
        Uu = np.linalg.svd(Yu)[0]; Ud = np.linalg.svd(Yd)[0]
        M = np.abs(Uu.conj().T @ Ud)[::-1, ::-1]
        out.append((M[0, 1], M[1, 2], M[0, 2]))
    return np.median(np.array(out), axis=0)
grid = []
for dd in (0.0, 0.005, 0.01, 0.02):
    for td in (0.0, 0.01, 0.03, 0.05, 0.1):
        m = ckm(dd, td)
        grid.append(dict(delta_d=dd, t_d=td, Vus=round(float(m[0]), 4), Vcb=round(float(m[1]), 4), Vub=round(float(m[2]), 5),
                         log_err=round(float(np.sum(np.abs(np.log10(np.maximum(m, 1e-9) / obs)))), 3)))
res['hankel_plus_deformation_grid'] = grid
res['best'] = min(grid, key=lambda g: g['log_err'])
# (3) heralded strange states
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
_k = dict(res)
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = _k
VW = [rays[r] / np.linalg.norm(rays[r]) for r in range(40)]
GW = np.array([[np.vdot(VW[a], VW[b]) for b in range(40)] for a in range(40)])
OW = np.abs(GW) < 1e-9; np.fill_diagonal(OW, False)
p = 0; a = next(x for x in range(40) if x != p and not OW[p, x])
Pp = np.eye(4) - np.outer(VW[p], VW[p].conj())
ideal = Pp @ VW[a]; prob = np.vdot(ideal, ideal).real; ideal /= np.linalg.norm(ideal)
res['herald_probability'] = round(float(prob), 6)
fid = {}
for eps in (0.0, 0.02, 0.05, 0.1, 0.2):
    fs = []
    for _ in range(2000):
        H = cg(4, 4); H = (H + H.conj().T) / 2; Ue = expm(1j * eps * H / np.linalg.norm(H, 2))
        x = Pp @ (Ue @ VW[a]); x /= np.linalg.norm(x); fs.append(abs(np.vdot(ideal, x)) ** 2)
    fid[str(eps)] = round(float(np.mean(fs)), 5)
res['heralded_strange_state_fidelity_vs_eps'] = fid
# (II) KS game classical value by ILP
bl = [sorted(b) for b in bases]
# variables: f_v (40 binary) ; for each basis C: s_C = number of ones in C ; score_C = 4 if s=1, 3 if s=0, 5-s if s>=2
# linearise: score_C = 3 + [s_C>=1] - (s_C - 1)*[s_C>=1] ... use one-hot z_{C,k} for k = 0..4 with sum_k k z = s_C
nV, nC = 40, len(bl)
nvar = nV + nC * 5
c = np.zeros(nvar)
score = {0: 3, 1: 4, 2: 3, 3: 2, 4: 1}
for Ci in range(nC):
    for k in range(5): c[nV + 5 * Ci + k] = -score[k]
A_eq, lb, ub = [], [], []
for Ci, C in enumerate(bl):
    row = np.zeros(nvar); row[nV + 5 * Ci: nV + 5 * Ci + 5] = 1; A_eq.append(row); lb.append(1); ub.append(1)
    row = np.zeros(nvar)
    for v in C: row[v] = 1
    for k in range(5): row[nV + 5 * Ci + k] = -k
    A_eq.append(row); lb.append(0); ub.append(0)
r_ = milp(c, constraints=LinearConstraint(np.array(A_eq), lb, ub), integrality=np.ones(nvar), bounds=Bounds(0, 1))
best_score = -r_.fun
res['ks_game_classical_value'] = round(float(best_score / (4 * nC)), 6)
res['ks_game_quantum_value'] = 1.0
res['ks_game_classical_ones'] = int(round(sum(r_.x[:nV])))
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12879b_ckm_strange_ksgame.json'), 'w'), indent=1, default=str)
