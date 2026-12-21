"""Pass 13024, part 1d (after reading b32c365d2 / 3ddf83d59).  The parallel ruling curve is the square torus (j = 1728), whose geometric
rotation group on three flux modes is <P, Q, F> (Fourier, order 4; order 108, part 1).  Does it select the model's shapes?
Arrow with character chi(F) in {1, i, -1, -i}; Sigma odd or even under F^2 = R."""
import itertools, json, os
import numpy as np
from toe_pass13023_clifford import P, Q, w, eps, absE, dlt, contains
F = np.array([[w ** (i * j) for j in range(3)] for i in range(3)]) / np.sqrt(3)
def inv(fields):
    dims = [1 if f[0] == "u" else 3 for f in fields]; N = int(np.prod(dims)); A = []
    for gi, g in enumerate((P, Q, F)):
        G = np.ones((1, 1))
        for f in fields:
            kind, chi = f[0], (f[1] if len(f) > 1 else 1)
            m = np.eye(1) if kind == "u" else (g if kind == "t" else g.conj())
            G = np.kron(G, m * (chi if gi == 2 else 1))
        A.append(G - np.eye(N))
    _, s, vh = np.linalg.svd(np.vstack(A)); return vh[np.sum(s > 1e-9):].conj()
O = {}
for chi in (1, 1j, -1, -1j):
    for sig in (1, -1):
        n = inv([("b",), ("b",), ("b", chi)] + ([("u", sig)] if sig == -1 else [])).reshape(-1, 3, 3, 3)
        r = dict(n=len(n), delta=contains(n, dlt) if len(n) else False, abs_eps=contains(n, absE) if len(n) else False, eps=contains(n, eps) if len(n) else False)
        O[f"chi(F)={chi}, Sigma {'odd' if sig < 0 else 'absent'}"] = r; print(f"chi(F)={chi!s:6s} Sigma {'odd' if sig < 0 else 'absent':7s}", r)
n = inv([("t",), ("b",), ("u",)]); O["psi X~ phi"] = len(n); print("psi X~ phi invariants:", len(n))
json.dump(O, open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "toe_pass13024_square.json"), "w"), indent=1, default=str)
