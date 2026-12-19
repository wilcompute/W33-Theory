"""Pass 13001, part 1.  HYPOTHESIS FIXED BEFORE RUNNING.  The three points are the zeros of one holomorphic vector field on CP2 (Euler number 3), i.e. the eigenvectors of one complex 3x3 matrix Phi with real eigenvalues l_A, sum 0.
 Local data at a zero: Jacobian determinant J_A = prod_B (l_B - l_A) and divergence -3 l_A.  Size of sector f at zero A:  c_fA = K_f J_A^p l_A^q  with integers p, q (|p|,|q| <= N); signs included (parity of p, q).
 8 size ratios (4 sectors x 2) against ONE real number and integers.  Score = chi2 with error s on each ln ratio.  Control: random ratios in the same box with random signs of the same kind.  Extended scan: half-integer powers of |J|^2 are already covered by integers."""
import json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def grid(n=3001):
    """all real trace-free triples up to scale: angle on a circle (Phi -> -Phi identified by overall sign per sector)"""
    t = np.linspace(0, np.pi, n, endpoint=False); e1, e2 = np.array([1, -1, 0]) / 2 ** .5, np.array([1, 1, -2]) / 6 ** .5; l = np.cos(t)[:, None] * e1 + np.sin(t)[:, None] * e2; J = np.stack([(l[:, 1] - l[:, 0]) * (l[:, 2] - l[:, 0]), (l[:, 0] - l[:, 1]) * (l[:, 2] - l[:, 1]), (l[:, 0] - l[:, 2]) * (l[:, 1] - l[:, 2])], 1); ok = (abs(l).min(1) > 1e-4) & (abs(J).min(1) > 1e-5); return l[ok], J[ok]
L_, J_ = grid()
def tables(N):
    lj, ll = np.log(abs(J_)), np.log(abs(L_)); dj, dl = lj[:, :2] - lj[:, 2:], ll[:, :2] - ll[:, 2:]; sj, sl = np.sign(J_), np.sign(L_); sj, sl = sj[:, :2] * sj[:, 2:], sl[:, :2] * sl[:, 2:]; P = [(p, q) for p in range(-N, N + 1) for q in range(-N, N + 1)]; pq = np.array(P)
    v = pq[:, 0][None, :, None] * dj[:, None, :] + pq[:, 1][None, :, None] * dl[:, None, :]; s = np.where(pq[:, 0][None, :, None] % 2, sj[:, None, :], 1) * np.where(pq[:, 1][None, :, None] % 2, sl[:, None, :], 1); return P, v, s
def score(D, S, tab, err):
    """D, S: (4,2) ln ratios and signs"""
    P, v, s = tab; tot = 0; pick = []
    for f in range(4):
        m = (((v - D[f]) / err) ** 2).sum(-1) + 1e6 * (s != S[f]).any(-1); k = m.argmin(1); tot = tot + m[np.arange(len(k)), k]; pick.append(k)
    i = int(np.argmin(tot)); return float(tot[i]), L_[i], [P[p[i]] for p in pick]
if __name__ == "__main__":
    out = {}; rg = np.random.default_rng(7); err = .08
    for i in (12, 3):
        z = np.array(json.load(open(os.path.join(ROOT, "data", f"toe_pass13000_joint_{i}.json")))[f"{i}_center2_free"]["x"]); D = np.array([z[3:5] - z[5], z[6:8] - z[8], z[11:13] - z[13], [-z[10], z[9] - z[10]]]); S = {12: [(-1, -1), (1, 1), (1, -1), (-1, -1)], 3: [(1, 1), (-1, -1), (-1, -1), (-1, -1)]}[i]; S = np.array(S, float)
        for N in (1, 2, 3, 4):
            tab = tables(N); c, l, pq = score(D, S, tab, err); C = []; pat = np.array([(1, 1), (-1, -1), (1, -1), (-1, 1)], float)
            for _ in range(120): R = D[rg.permutation(4)] * 0; R = np.sort(np.stack([rg.uniform(-9, 9, 4) * np.array([1, .3, .6, .3]), rg.uniform(-4, 4, 4) * np.array([1, .6, .5, .4])], 1), 1); C.append(score(R, pat[rg.integers(0, 4, 4)], tab, err)[0])
            p = float(np.mean(np.array(C) <= c)); out[f"{i}_{N}"] = dict(chi2=c, lam=(l / abs(l).max()).tolist(), powers=pq, p=p, control_median=float(np.median(C))); print(f"version {i}, |powers| <= {N}: chi2 {c:.1f} (8 ratios, error {err}), eigenvalues {np.round(l/abs(l).max(),3)}, (p,q) u,d,e,nu = {pq}, random as good {p:.3f}, random median {np.median(C):.1f}", flush=True)
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13001_zeros.json"), "w"), indent=1)
