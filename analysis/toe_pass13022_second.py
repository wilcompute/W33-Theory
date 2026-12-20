"""Pass 13022, part 1b.  With a Z4 under which partners X, X~ carry 1, flavons (S, a) carry 2 and psi 0, phi 3, the coupling psi X~ phi
gets flavons only in pairs.  Tolerance of every second-order shape built from S and a (unit-normalised) at eps = 1e-2."""
import json, os, numpy as np
from toe_pass13022_protect import theta, Sn, A, absA, aa, ROOT
rng = np.random.default_rng(11); B = absA
shapes = {"(|a|o)^2": B @ B, "{S,|a|o}": Sn @ B + B @ Sn, "S|a|oS": Sn @ B @ Sn, "a a^T": aa, "[a]x^2": A @ A, "{S,i[a]x}": 1j * (Sn @ A + A @ Sn),
          "|a|o i[a]x + h.c.": 1j * (B @ A - A @ B)}
O = {}
for nm, D in shapes.items():
    D = D / np.abs(D).max(); th = theta(D, D, 1e-2, rng); O[nm] = dict(theta=th, tol=1e-2 * 1.2e-10 / th); print(f"{nm:20s} theta(1%)={th:.1e} tolerance={min(O[nm]['tol'],1):.1e}")
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13022_second.json"), "w"), indent=1, default=float)
