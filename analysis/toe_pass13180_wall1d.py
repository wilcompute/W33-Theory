"""Pass 13180 B2: a prepared wall.  Chain of 48 points, closed in a ring: half left state, half mirror state, small random push, pull .5 between neighbours; relax.  Cases: no coloured numbers; coloured numbers with price m2 = .3, .1, .03, .01, 0."""
import json
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from toe_pass13180_law import e, ix
from toe_pass13180_walls import parts, grad, state, C, ETA, DE
def run(a):
    m2, colour, seed = a; r = np.random.default_rng(seed); n = 48; Kp = .5; cut = (np.arange(27) < (27 if colour else 9))[:, None]; A, B = state(e[ix(2, 2)], e[ix(2, 1)]), state(e[ix(2, 2)], e[ix(1, 2)]); nm = lambda X: X / np.sqrt((abs(X) ** 2).sum((-1, -2), keepdims=True)); X = np.array([A if k < n // 2 else B for k in range(n)]); X = nm(X + .02 * cut * (r.normal(size=X.shape) + 1j * r.normal(size=X.shape))); h = .15; T = []
    for k in range(6001):
        if k % 500 == 0: gr = Kp * (abs(X - np.roll(X, 1, 0)) ** 2).sum(); v = sum(parts(X, C, ETA, DE, m2)).sum() - .875 * n; Y = X[:, :9].reshape(n, 3, 3, 3); w = (abs(Y) ** 2).sum((1, 2, 3)); p = [(abs(np.einsum(s, Y, Y.conj())) ** 2).sum((-1, -2)) / w ** 2 for s in ("nabf,ncbf->nac", "nabf,nacf->nbc")]; T.append([k, float(gr + v), float((p[0] > .95).mean()), float((p[1] > .95).mean()), float((1 - w).max())])
        X = nm(X - h * cut * (grad(X, C, ETA, DE, m2) - 2 * Kp * (np.roll(X, 1, 0) + np.roll(X, -1, 0))) / 2)
    return dict(m2=m2, colour=colour, seed=seed, run=T)
if __name__ == "__main__":
    J = [(0., 0, s) for s in (0, 1)] + [(m, 1, s) for m in (.3, .1, .03, .01, 0.) for s in (0, 1)]
    with ProcessPoolExecutor(6) as ex: R = list(ex.map(run, J))
    for z in R: print(z["m2"], z["colour"], z["seed"], *[np.round(z["run"][i], 4).tolist() for i in (0, 1, 5, -1)])
    json.dump(R, open("../data/toe_pass13180_wall1d.json", "w"), indent=1)
