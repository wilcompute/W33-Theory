"""Pass 13023, part 1b.  Is chi(D) = omega a genuine character of G = <P, Q, R, D>?  Close the group on (M, chi) pairs and check that
chi is a function of M (no element appears with two characters).  Also report |G| and whether G sits inside the Clifford group 648."""
import json, os, numpy as np
from toe_pass13023_clifford import P, Q, R, D, w
def key(M): return tuple(np.concatenate([np.round(M.real, 5) + 0., np.round(M.imag, 5) + 0.]).ravel())
def close(gens):
    seen = {key(np.eye(3)): (np.eye(3), 1)}; frontier = [(np.eye(3), 1 + 0j)]; clash = 0
    while frontier:
        nxt = []
        for M, c in frontier:
            for G, g in gens:
                N, n = G @ M, g * c; k = key(N)
                if k in seen:
                    if abs(seen[k][1] - n) > 1e-6: clash += 1
                else: seen[k] = (N, n); nxt.append((N, n))
        frontier = nxt
    return len(seen), clash
out = {}
for name, chi in (("chi(D)=w", w), ("chi(D)=1", 1)):
    n, clash = close([(P, 1), (Q, 1), (R, 1), (D, chi)]); out[name] = dict(order=n, clashes=clash); print(name, out[name])
json.dump(out, open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "toe_pass13023_clifford_check.json"), "w"), indent=1)
