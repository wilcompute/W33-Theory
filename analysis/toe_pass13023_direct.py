"""Pass 13023, part 3.  Direct Yukawas psi psi phi phi.  Twist: 1+1+0+0 -> needs two flavons (charge 2 each).  chi(D): only t t
(a t and a a carry omega, omega^2).  Contract the invariant tensors psi(t) psi(t) t(b) t(b) with the fitted t (fixed-point basis) and
report the shape.  Size: delta y ~ (v'/M_Pl)(t_max/M_Pl)^2 relative to the light Yukawas."""
import itertools, json, os, numpy as np
from toe_pass13023_clifford import invariants, w
from toe_pass13022_protect import S, v, ROOT
t = np.diag(S) / np.diag(S).max(); MPL = 2.4e18
O = dict(allowed={"tt": True, "ta": abs(w - 1) < 1e-9, "aa": abs(w * w - 1) < 1e-9})
rows = []
for T in invariants([("t",), ("t",), ("b",), ("b",)]):
    C = np.einsum("ijkl,k,l->ij", T.reshape(3, 3, 3, 3), t, t); C = C / np.abs(C).max()
    rows.append(dict(diag=np.round(np.diag(C).real, 6).tolist(), offdiag_max=float(np.abs(C - np.diag(np.diag(C))).max())))
O["shapes"] = rows; O["delta_y"] = v / MPL * (np.diag(S).max() / MPL) ** 2
O["relative_to_y_u, y_d (first family at v')"] = [O["delta_y"] / 3.37e-6, O["delta_y"] / 7.5e-6]
for k, x in O.items(): print(k, x)
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13023_direct.json"), "w"), indent=1, default=float)
