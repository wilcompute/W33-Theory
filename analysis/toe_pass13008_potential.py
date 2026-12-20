"""Pass 13008, part 4.  Which field content can align S and a as the quark data require (S eigenvalues 1, .00197, 6.6e-6; a = (.00097, -.0101, .2436), all three components nonzero)?
 Renormalizable SO(3) potential of a symmetric 3x3 field S and vectors v_1..v_n.  Orientation part only: rotate everything with fixed lengths, S = diag, stationarity under rotating each vector and S.
 One vector: impossible (Pass 13007).  Two vectors: the gradient is linear in the couplings, so we look for couplings with zero gradient and a positive Hessian on all 6 + 3n fields (3 zero modes = rotations), maximizing the smallest nonzero eigenvalue (normalized couplings)."""
import os, json, itertools, math
import numpy as np, sympy as sp, cvxpy as cp
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def invariants(n):
    s = sp.symbols("s11 s22 s33 s12 s13 s23"); S = sp.Matrix([[s[0], s[3], s[4]], [s[3], s[1], s[5]], [s[4], s[5], s[2]]]); vs = [sp.Matrix(sp.symbols(f"v{k}_1 v{k}_2 v{k}_3")) for k in range(n)]; x = list(s) + [q for v in vs for q in v]
    t1, t2, t3 = S.trace(), (S * S).trace(), (S**3).trace(); pr = list(itertools.combinations_with_replacement(range(n), 2)); d = {p: (vs[p[0]].T * vs[p[1]])[0] for p in pr}; e1 = {p: (vs[p[0]].T * S * vs[p[1]])[0] for p in pr}; e2 = {p: (vs[p[0]].T * S * S * vs[p[1]])[0] for p in pr}
    I = {"t1": t1, "t2": t2, "t11": t1**2, "t3": t3, "t12": t1 * t2, "t111": t1**3, "t22": t2**2, "t13": t1 * t3, "t1111": t1**4, "t112": t1**2 * t2}
    for p in pr: I.update({f"d{p}": d[p], f"e{p}": e1[p], f"q{p}": e2[p], f"t1d{p}": t1 * d[p], f"t2d{p}": t2 * d[p], f"t11d{p}": t1**2 * d[p], f"t1e{p}": t1 * e1[p]})
    for p, q in itertools.combinations_with_replacement(pr, 2): I[f"dd{p}{q}"] = d[p] * d[q]
    return x, I
def analyse(n, pts, iters=400, sc=None):
    x, I = invariants(n); names = list(I); G = [sp.lambdify(x, [sp.diff(f, q) for q in x]) for f in I.values()]; H = [sp.lambdify(x, sp.hessian(f, x).tolist()) for f in I.values()]; best = None
    for z in pts:
        g = np.array([np.array(f(*z), float) for f in G]).T; h = np.array([np.array(f(*z), float) for f in H]); nn = np.maximum(np.abs(h).max((1, 2)), np.abs(g).max(0)); g, h = g / nn, h / nn[:, None, None]   # normalized couplings
        u, sv, vt = np.linalg.svd(g / np.maximum(np.abs(g).max(1, keepdims=True), 1e-300)); r = int((sv > 1e-11 * sv[0]).sum()); N = vt[r:]; HN = np.einsum("ak,kij->aij", N, h)
        S = np.array([[z[0], z[3], z[4]], [z[3], z[1], z[5]], [z[4], z[5], z[2]]]); Z = []
        for k in range(3):
            E = np.zeros((3, 3)); i, j = [(0, 1), (0, 2), (1, 2)][k]; E[i, j], E[j, i] = 1, -1; D = E @ S - S @ E; Z.append(np.r_[D[0, 0], D[1, 1], D[2, 2], D[0, 1], D[0, 2], D[1, 2], np.concatenate([E @ np.array(z[6 + 3 * m:9 + 3 * m]) for m in range(n)])])
        Q = np.linalg.qr(np.array(Z).T, mode="complete")[0][:, 3:]; P = np.einsum("ia,kij,jb->kab", Q, HN, Q); D0 = P.shape[1]
        # semidefinite program: maximize t with sum c P >= t, |c| <= 1 (a bound on every normalized coupling)
        m = len(P); c = cp.Variable(m); t_ = cp.Variable(); Y = sum(c[k] * ((P[k] + P[k].T) / 2) for k in range(m)); pb = cp.Problem(cp.Maximize(t_), [Y - t_ * np.eye(D0) >> 0, cp.abs(c) <= 1]); pb.solve(solver="CLARABEL")
        t = (np.linalg.eigvalsh(np.einsum("k,kab->ab", c.value, (P + P.transpose(0, 2, 1)) / 2))[0], t_.value) if c.value is not None else None
        if t and (best is None or t[0] > best[0]): best = (float(t[0]), float(t[1]), len(N), [float(q) for q in z])
    return best
if __name__ == "__main__":
    rng = np.random.default_rng(0); out = {}
    print("sanity, one vector along an axis:", analyse(1, [[1., .4, .15, 0, 0, 0, 0, 0, .8]])[:3])
    mild = [1., .4, .15, 0, 0, 0]; a = [.3, -.5, .8]; out["one_vector_generic"] = analyse(1, [mild + a])[:3]; print("one vector, generic direction, mild S: best smallest eigenvalue", out["one_vector_generic"])
    r = analyse(2, [mild + a + list(rng.normal(size=3)) for _ in range(6)]); out["two_vectors_mild"] = r; print("two vectors, mild S:", r)
    D = [1., .00197, 6.6e-6, 0, 0, 0, .000975, -.01015, .2436]; r = analyse(2, [D + list(rng.choice([-1, 1], 3) * 10 ** rng.uniform(-3, 0, 3)) for _ in range(10)]); out["two_vectors_data"] = r; print("two vectors, S and a from the data:", r)
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13008_potential.json"), "w"), indent=1)
    # wider search over the second vector; also planar first vector (two nonzero components)
    import warnings; warnings.filterwarnings("ignore")
    pts = [mild + a + (rng.normal(size=3) * 10 ** rng.uniform(-.7, .7)).tolist() for _ in range(150)]; r = analyse(2, pts); out["two_vectors_mild_150"] = r; print("two vectors, 150 random second vectors:", r)
    r = analyse(1, [mild + [.6, 0, .8], mild + [.6, .8, 0], mild + [0, .6, .8]]); out["one_vector_planar"] = r; print("one vector in a principal plane:", r)
    r = analyse(3, [mild + a + rng.normal(size=6).tolist() for _ in range(12)]); out["three_vectors_mild"] = r; print("three vectors, 12 random choices:", r)
    r = analyse(3, [D + list(rng.choice([-1, 1], 6) * 10 ** rng.uniform(-3, 0, 6)) for _ in range(12)]); out["three_vectors_data"] = r; print("three vectors, data S and a:", r)
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13008_potential.json"), "w"), indent=1)
