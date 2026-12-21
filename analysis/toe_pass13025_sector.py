"""Pass 13025, part 1b.  On the twelve-flux hexagonal torus: restrict the rotation and the qutrit translations X^4, Z^4 to the K = +3
eigenspace (the sector where the parallel operator gives the lepton weight) and to a K = -1 triplet; group order mod phases."""
import json, os, numpy as np
from toe_pass13025_flux12 import solve, rots, tau, X, Z, K, u, v, ROOT, N
import toe_pass13024_conj as C
U60, r, _ = solve(rots["60"], tau, 0, 0)
w_, V = np.linalg.eigh((K + K.conj().T) / 2); plus = V[:, np.isclose(w_, 3)]
X4, Z4 = np.linalg.matrix_power(X, 4), np.linalg.matrix_power(Z, 4)
def restrict(B, M): return B.conj().T @ M @ B
O = {"plus_dim": plus.shape[1]}
gens = [restrict(plus, M) for M in (X4, Z4, U60)]
O["closed"] = [float(np.abs(plus @ g - M @ plus).max()) for g, M in zip(gens, (X4, Z4, U60))]
G = C.closure(gens); O["group_mod_phases_on_K+3"] = len(G)
# compare with G162 / geometric 3-flux group: element-order profile
def morder(M):
    Vv = M.copy()
    for n in range(1, 60):
        if np.allclose(Vv, Vv[0, 0] * np.eye(3), atol=1e-7) and abs(Vv[0, 0]) > 1e-9: return n
        Vv = Vv @ M
from collections import Counter
O["order_profile"] = dict(sorted(Counter(morder(M) for M in G.values()).items()))
print(O)
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13025_sector.json"), "w"), indent=1, default=str)
