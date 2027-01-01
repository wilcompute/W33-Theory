"""Pass 13197 H: the neutrino problem of the recipe without left overs.  no partner of N, so B-L breaks by a scalar N of size v, and N pairs with the B-L gaugino (mass Mg).
 mass matrix in (nu, N, gaugino): [[0, m, 0], [m, 0, g v], [0, g v, Mg]], m = y_nu 174 GeV.  lightest mass about Mg m^2 / (g v)^2."""
import json
import numpy as np
def light(m, gv, M): return float(M * m ** 2 / (m ** 2 + gv ** 2))         # exact determinant M m^2 over the heavy pair
if __name__ == "__main__":
    a = np.array([[0, 100., 0], [100, 0, 5e3], [0, 5e3, 3e3]]); e = float(np.min(np.abs(np.linalg.eigvalsh(a)))); o = dict(check=[e, light(100., 5e3, 3e3)], rows=[])
    for S in (1e4, 1e5, 1e10, 1e14, 6e14): o["rows"].append(dict(scale=S, light_eV=light(120., S, S) * 1e9))
    o["scale_for_0.05eV"] = 120. ** 2 / .05e-9; o["yukawa_for_0.05eV_at_35TeV"] = float(np.sqrt(.05e-9 * 3.5e4) / 174); print(o); json.dump(o, open("../data/toe_pass13197_neutrino.json", "w"), indent=1)
