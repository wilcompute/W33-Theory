"""Pass 13181 B and E.  E: energies built from squares.  X in 27 x 3, Z in its mirror set 27bar x 3:  V = l2 |J(x,x,.)|^2 + l2 |J(z,z,.)|^2 + (g2/2) sum_a (x+ T_a x - z^T T_a z*)^2.
 (1) with Z = X* the forces cancel: V = 0 for one, two and three heights, so nothing is chosen.  (2) with X only, V > 0.  size of both against the seen vacuum energy.
 B: strength of the heavy neutral masses.  operator h h / M: M = Planck (13180) or the string scale 5.27e17 g GeV (known one-loop relation of the heterotic string); every light mass goes as 1/strength."""
import json
import numpy as np
import toe_pass13180_law as L
from toe_pass13181_force import W_matrix, merge
if __name__ == "__main__":
    W, H = W_matrix(); r = np.random.default_rng(0); D = lambda X, Z: float(((np.einsum("if,aij,jf->a", X.conj(), H, X) - np.einsum("if,aji,jf->a", Z.conj(), H, Z)).real ** 2).sum()) / 2; o = {"with mirror": {}, "alone": {}}
    for k in (1, 2, 3):
        A = np.linalg.qr(r.normal(size=(3, k)) + 1j * r.normal(size=(3, k)))[0]; X = np.stack(L.HE["left"][:k], 1) @ A.T * np.sqrt(1 / k); o["with mirror"][k] = D(X, X.conj()) + float(merge(X)) + float(merge(X.conj())); o["alone"][k] = D(X, 0 * X) + float(merge(X))
    obs = (2.24e-12) ** 4; h = 1.2e16; g2 = .5; o["choice energy / seen, heights 1.2e16 GeV"] = (o["alone"][1] - o["alone"][2]) * g2 * h ** 4 / obs; o["choice energy / seen, from partner masses 13 TeV"] = (13e3 * h) ** 2 / obs
    N = json.load(open("../data/toe_pass13180_neutrino.json")); o["neutral"] = {}
    for g in (.5, .7, 1.): s = 2.435e18 / (5.27e17 * g); o["neutral"][g] = dict(strength=s, **{x: [v / s for v in N[x]["splitting_given_mixing"]] for x in ("0.667", "1.000", "1.500", "1.800")})
    o["strength_needed"] = {x: N[x]["splitting_given_mixing"][1] / .0501 for x in ("0.667", "1.000", "1.500", "1.800")}
    print(json.dumps(o, indent=1)); json.dump(o, open("../data/toe_pass13181_squares.json", "w"), indent=1)
