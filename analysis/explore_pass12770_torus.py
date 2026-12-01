r"""Pass 12770 add-on: topological (near-)degeneracy on the 2x2 triangular torus.
The seam-twist test in explore_pass12770_round.py is a pure gauge transformation on this lattice (each plaquette crosses the seam with net sign 0),
so its zero gap carries no information.  Instead: the lowest 9 levels of the unitary-gauge Z3 gauge-Higgs Hamiltonian.  In a deconfined Z3 phase on
a torus the 3^2 = 9 holonomy sectors become nearly degenerate (splitting ~ tunnelling); in the Higgs region (J comparable to K) the ground state is
unique with a gap of order J.  SM-code vertices (K/J = 49/12) vs Golay (K/J = 1036).
usage: py -3 analysis/explore_pass12770_torus.py"""
import json, math, os, sys, itertools
import numpy as np
from scipy.sparse.linalg import eigsh, LinearOperator
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12770_round.py"), encoding="utf-8").read()
part = src.split("def torus22():")[1].split("def ground(")[0]
G = dict(np=np, math=math, itertools=itertools)
exec("def torus22():" + part, G)
NL, F, seam = G["torus22"](); plaq, link = G["model"](NL, F, seam)
def levels(K, J, h, k=10):
    diag = -2 * K * plaq - 2 * J * link; dim = len(diag)
    def mv(x):
        X = x.reshape([3] * NL); acc = np.zeros_like(X)
        for ax in range(NL):
            acc += np.roll(X, 1, axis=ax) + np.roll(X, -1, axis=ax)
        return diag * x - h * acc.reshape(-1)
    w = eigsh(LinearOperator((dim, dim), matvec=mv, dtype=float), k=k, which="SA", tol=1e-9, maxiter=20000, return_eigenvectors=False)
    return np.sort(w)
out = {}
for name, r in (("SM code", 49 / 12), ("Golay g/D=0.1", 1035.72241183), ("pure gauge J=0", None)):
    rows = []
    for h in (0.02, 0.05, 0.1, 0.2, 0.4, 0.8):
        J = 0.0 if r is None else 1.0 / r
        w = levels(1.0, J, h)
        spread9 = float(w[8] - w[0]); gap10 = float(w[9] - w[8]); gap1 = float(w[1] - w[0])
        rows.append(dict(h=h, E=w.tolist(), gap_E1_E0=gap1, spread_lowest9=spread9, gap_9_to_10=gap10, ratio=spread9 / gap10 if gap10 > 0 else None))
        print(f"{name:15s} h/K={h:4.2f}: E1-E0 {gap1:.3e}; spread of lowest 9 {spread9:.3e}; gap to 10th {gap10:.3e} -> spread/gap {spread9/gap10 if gap10>0 else float('nan'):.3f}", flush=True)
    out[name] = rows
json.dump(dict(rows=out, note="9-fold near-degeneracy (spread << gap to 10th level) = deconfined Z3 topological order on the torus"),
          open(os.path.join(ROOT, "data", "explore_pass12770_torus.json"), "w"), indent=1)
