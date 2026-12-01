r"""Pass 12772 (1): from Gauss-law topological sectors to the 12J lifting, with dynamical Z3 matter on the 2x2 triangular torus.
Unitary gauge (12 link qutrits) plus the matter on-site term, which in unitary gauge is the vertex gauge shift G_v (+1 on links entering v,
-1 on links leaving v):  H = -2K sum cos(plaquette) - 2J sum cos(link) - h sum (X_e + X_e^dag) - g sum_v (G_v + G_v^dag),  K = 1.
At J = 0 every G_v commutes with H; g > 0 selects the charge-free sector, so the low spectrum is the 9 electric sectors of Pass 12771 (split
~ h^4 on this torus) shifted by -8g.  J != 0 (Higgs hopping) breaks the electric centre symmetry: the 9 sectors split by charge-pair
tunnelling around the torus (expected ~ J^2/g per length-2 cycle) and, once J dominates, collapse onto the unique Higgs ground state with
the 12J gap.  Lowest 12 levels by block LOBPCG (handles exact degeneracies), for g = 3, h/K = 0.1 and J from 0 to the SM value 12/49.
usage: py -3 analysis/explore_pass12772_matter.py"""
import json, math, os, itertools, time
import numpy as np
from scipy.sparse.linalg import lobpcg, LinearOperator
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12770_round.py"), encoding="utf-8").read()
part = src.split("def torus22():")[1].split("def ground(")[0]
G = dict(np=np, math=math, itertools=itertools)
exec("def torus22():" + part, G)
NL, F, seam = G["torus22"](); plaq, link = G["model"](NL, F, seam)
dim = 3 ** NL
V = {(i, j): 2 * i + j for i in range(2) for j in range(2)}; tails, heads = [], []
for (i, j) in V:
    for d, (di, dj) in (("x", (1, 0)), ("y", (0, 1)), ("d", (1, 1))):
        tails.append(V[(i, j)]); heads.append(V[((i + di) % 2, (j + dj) % 2)])
vmoves = []
for v in range(4):
    m = {}
    for e in range(NL):
        s = (1 if heads[e] == v else 0) - (1 if tails[e] == v else 0)
        if s:
            m[e] = s % 3
    vmoves.append(m)
# consistency: G_v commutes with every plaquette
digits = np.indices([3] * NL).reshape(NL, -1)
for m in vmoves:
    for f in F:
        assert sum(sg * m.get(e, 0) for e, sg in f) % 3 == 0


def roll(X, m, sgn=1):
    axes = tuple(m)
    return np.roll(X, tuple(sgn * m[a] for a in axes), axis=axes)


def lowest(J, h, g, k=12, X0=None):
    diag = -2 * plaq - 2 * J * link
    def mv(x):
        x = np.asarray(x); single = x.ndim == 1
        Xs = x.reshape(dim, -1); out = np.empty_like(Xs)
        for c in range(Xs.shape[1]):
            T = Xs[:, c].reshape([3] * NL); acc = np.zeros_like(T)
            for a in range(NL):
                acc += np.roll(T, 1, axis=a) + np.roll(T, -1, axis=a)
            acc2 = np.zeros_like(T)
            for m in vmoves:
                acc2 += roll(T, m) + roll(T, m, -1)
            out[:, c] = diag * Xs[:, c] - h * acc.reshape(-1) - g * acc2.reshape(-1)
        return out[:, 0] if single else out
    A = LinearOperator((dim, dim), matvec=mv, matmat=mv, dtype=float)
    pre = 1.0 / (diag - diag.min() + 1.0)
    M = LinearOperator((dim, dim), matvec=lambda x: pre * x if np.ndim(x) == 1 else pre[:, None] * x,
                       matmat=lambda x: pre[:, None] * x, dtype=float)
    if X0 is None:
        X0 = np.random.default_rng(7).standard_normal((dim, k))
    w, Vv = lobpcg(A, X0, M=M, largest=False, tol=1e-9, maxiter=400)
    o = np.argsort(w)
    return w[o], Vv[:, o]


if __name__ == "__main__":
    out = dict(g=3.0, h=0.1, rows=[])
    X0 = None
    for J in (0.0, 0.001, 0.003, 0.01, 0.03, 0.1, 12 / 49):
        t0 = time.time(); w, X0 = lowest(J, 0.1, 3.0, X0=X0)
        rel = (w - w[0]).tolist()
        out["rows"].append(dict(J=J, levels_minus_E0=rel, spread9=rel[8], gap_9_10=rel[9] - rel[8], E1_E0=rel[1]))
        print(f"J = {J:.4f}: levels - E0 {np.array2string(np.array(rel), precision=6, max_line_width=250)}  ({time.time()-t0:.0f}s)", flush=True)
    json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12772_matter.json"), "w"), indent=1)
