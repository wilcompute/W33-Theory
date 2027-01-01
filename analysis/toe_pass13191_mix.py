"""Pass 13191 C2: the Z5 mass tables with the quark mixings added (Vus .225, Vcb .042, Vub .0037), and a control: same fit for clocks with other labels and sizes.  nine numbers, one eps, choices of two Higgs labels and the step."""
import itertools, json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from toe_pass13191_clock import table, SEEN
r = np.random.default_rng(0); Y = [np.exp(.5 * r.normal(size=(150, 3, 3))) * np.exp(2j * np.pi * r.random((150, 3, 3))) for _ in range(3)]; CK = np.log10([.225, .042, .0037]); SE = {k: np.log10(v) for k, v in SEEN.items()}
def score(Nu, Nd, e, mix):
    U, D, L = (np.linalg.svd(y * e ** n) for y, n in zip(Y, (Nu, Nd, Nd))); d = []
    for (k, s) in (("up", U), ("down", D), ("lepton", L)): d.append(np.median(np.log10(s[1][:, 1:] / s[1][:, :1] + 1e-30), 0) - SE[k])
    if mix: V = abs(np.einsum("nia,nib->nab", U[0].conj(), D[0])); d.append(np.median(np.log10(np.array([V[:, 2, 1], V[:, 1, 0], V[:, 2, 0]]).T + 1e-30), 0) - CK)     # order heavy to light: 0 = top
    return float(np.sqrt((np.concatenate(d) ** 2).mean()))
def best(z):
    q, n, mix = z; B = (9,)
    for s in range(1, n // 2 + 1):
        for b in (True, False):
            for cu, cd in itertools.product(range(n), repeat=2):
                Nu, Nd = table(q, cu, s, b, n), table(q, cd, s, b, n); B = min(B, min((score(Nu, Nd, e, mix), float(e), cu, cd, s, b) for e in np.logspace(-2, -.4, 7)))
    return dict(labels=list(map(int, q)), n=n, mixings=mix, misfit=B[0], eps=B[1], choice=B[2:])
if __name__ == "__main__":
    J = [((2, -2, 0), 5, False), ((2, -2, 0), 5, True), ((3, -3, 0), 7, True), ((2, -2, 0), 8, True)] + [((a, b, -a - b), n, True) for n, a, b in ((5, 1, 1), (5, 0, 0), (5, 2, 2), (7, 1, 1), (7, 1, 2), (7, 2, 2), (6, 1, 2), (6, 1, 5), (4, 1, 3), (3, 1, 2))]
    with ProcessPoolExecutor(6) as ex: O = list(ex.map(best, J))
    for z in O: print(z)
    json.dump(O, open("../data/toe_pass13191_mix.json", "w"), indent=1)
