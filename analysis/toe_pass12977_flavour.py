"""Pass 12977, part 1: flavour under Higgs Parity, redone WITHOUT the seesaw approximation.  Pass 12976 used Y = x M^-1 x^dagger, valid only for M >> x v'.
Here the light states are the exact null vectors of the heavy mass matrices (v' = 1):
  down: D (M_d D^c + x_d^dag d^c);  up (45): U (M_u U^c + x_u^dag u^c) and Qbar' (M_u Q' + x_u^T Q);  Y_d = N_q^T x_d N_D,  Y_u = N_q^T x_u N_U + N_Q'^T x_u^T N_uc.
Parity is used: one family charge q_i for Q_i and Q^c_i.  x_ia = eps^(q_i + r_a) c_ia, M_a = eps^(-p_a) m_a.  The 'direct' limit (M_3 < x v') is the mechanism of
Carrasco-Martinez, Hall, Harigaya, Langhoff 2506.20708.  Null and windows as before; the number of charge choices is held equal to the null's 3150."""
import itertools, json, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}; e = .2
T = np.array([1 / 290, 1 / 600, 1 / 50, 1 / 20, .225, .042, .0037])
def ok(o): return np.all(np.abs(np.log10(np.maximum(o, 1e-30) / T)) < .5, axis=-1)
def obs(Yu, Yd):
    Uu, su, _ = np.linalg.svd(Yu); Ud, sd, _ = np.linalg.svd(Yd); V = np.abs(np.einsum("nji,njk->nik", Uu.conj(), Ud))
    return np.stack([su[:, 1] / su[:, 0], su[:, 2] / su[:, 1], sd[:, 1] / sd[:, 0], sd[:, 2] / sd[:, 1], V[:, 2, 1], V[:, 1, 0], V[:, 2, 0]], -1)
def sample(seed, n):
    r = np.random.default_rng(seed); c = lambda: np.exp(r.normal(0, .5, (n, 3, 3))) * np.exp(1j * r.uniform(0, 2 * np.pi, (n, 3, 3)))
    m = lambda: np.exp(r.normal(0, .5, (n, 3))) * r.choice([-1., 1.], (n, 3)); return c(), c(), m(), m()
cut = lambda S, n: tuple(a[:n] for a in S)
pw = lambda q: e ** np.array(q, float)
def null(xT, M):
    """light 3-space of  M_a X_a + sum_i xT_ai f_i = 0 ; returns (f part, X part), each n x 3 x 3 (rows: component, columns: light state)."""
    n = len(xT); A = np.concatenate([xT, M[:, :, None] * np.eye(3)], axis=2); vh = np.linalg.svd(A)[2][:, 3:, :].conj(); return vh[:, :, :3].transpose(0, 2, 1), vh[:, :, 3:].transpose(0, 2, 1)
def model(S, q, pu, pd, rd):
    xu = S[0] * pw(q)[None, :, None]; xd = S[1] * pw(q)[None, :, None] * pw(rd)[None, None, :]; Mu, Md = S[2] / pw(pu), S[3] / pw(pd); dag = lambda x: x.conj().transpose(0, 2, 1)
    uc, U = null(dag(xu), Mu); dc, D = null(dag(xd), Md); Q, Qp = null(xu.transpose(0, 2, 1), Mu)
    t = lambda a: a.transpose(0, 2, 1); return t(Q) @ xu @ U + t(Qp) @ dag(xu) @ uc, t(Q) @ xd @ D
def fn(S, Q, U, D): return S[0] * (pw(Q)[:, None] * pw(U)), S[1] * (pw(Q)[:, None] * pw(D))
desc = lambda m: [t for t in itertools.product(range(m + 1), repeat=3) if t[0] >= t[1] >= t[2] == 0]
S1, S2, S3 = sample(1, 600), sample(3, 12000), sample(2, 60000)
def best(f, combos):
    a = sorted(((ok(obs(*f(S1, *c))).mean(), i) for i, c in enumerate(combos)), reverse=True)[:60]; b = sorted(((ok(obs(*f(cut(S2, 3000), *combos[i]))).mean(), i) for _, i in a), reverse=True)[:10]
    i = max((ok(obs(*f(S2, *combos[i]))).mean(), i) for _, i in b)[1]; o = obs(*f(S3, *combos[i])); return float(ok(o).mean()), combos[i], (np.median(o, 0) / T).round(2).tolist()
rng = np.random.default_rng(5)
allc = [(q, (a, b, c), (d, f, g), (0, 0, r)) for q in desc(3) for a in range(5) for b in range(3) for c in (0, 1) for d in range(4) for f in range(3) for g in (0, -1, -2, -4) for r in range(4) if q[0] > 0]
pick = lambda L: [L[i] for i in sorted(rng.choice(len(L), min(3150, len(L)), replace=False))]
direct = [c for c in allc if c[2][2] == -4]; see = [(c[0], tuple(x + 6 for x in c[1]), tuple(x + 6 for x in c[2][:2]) + (6,), (0, 0, 0)) for c in allc if c[2][2] == 0 and c[3][2] == 0]
for lab, f, L in (("null: textbook FN (Q,U,D free)", fn, [(a, b, c) for a in desc(4) for b in desc(5) for c in desc(3)]), ("parity, seesaw limit (control: Pass 12976)", model, pick(see)),
                  ("parity, exact, any M", model, pick(allc)), ("parity, exact, direct third-family down quark", model, pick(direct))):
    P, c, m = best(f, L); res[lab] = dict(P=P, charges=c, scanned=len(L), median_over_target=m); print(f"{lab}: P = {P:.4f} at {c} ({len(L)} choices) median/target {m}", flush=True)
# what the winning texture costs in couplings: is x <= 1, and which sizes are assumed
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12977_flavour.json"), "w"), indent=1)
