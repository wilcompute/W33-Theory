"""Pass 13179 A2: the same law as a LOCAL law in space.  27 complex numbers of length 1 at every point of an L^3 box, neighbours pull each other, V = -(P_L+P_R) + ga P_F + ka det(rho_F) at each point; cool from a random start (noise falls to zero).  do points reach the two-height state (P_L,P_R,P_F) = (1,.5,.5) or its mirror?  forces (gauge links) switched off."""
import json, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
def rho(X): return np.einsum("...abf,...cbf->...ac", X, X.conj()), np.einsum("...abf,...acf->...bc", X, X.conj()), np.einsum("...abf,...abg->...fg", X, X.conj())
def V(X, ga, ka): L, R, F = rho(X); p = [np.einsum("...ab,...ba->...", r, r).real for r in (L, R, F)]; return p, -(p[0] + p[1]) + ga * p[2] + ka * np.linalg.det(F).real
def grad(X, ga, ka):
    L, R, F = rho(X); t = np.trace(F, axis1=-2, axis2=-1).real[..., None, None]; F2 = F @ F; adj = F2 - t * F + .5 * (t ** 2 - np.trace(F2, axis1=-2, axis2=-1).real[..., None, None]) * np.eye(3)
    return 2 * (-2 * np.einsum("...ac,...cbf->...abf", L, X) - 2 * np.einsum("...bc,...acf->...abf", R, X) + np.einsum("...fg,...abg->...abf", 2 * ga * F + ka * adj, X))
def run(a):
    ga, ka, K, seed, n = a; r = np.random.default_rng(seed); l = 10; c = lambda: r.normal(size=(l, l, l, 3, 3, 3)) + 1j * r.normal(size=(l, l, l, 3, 3, 3)); nm = lambda X: X / np.sqrt((abs(X) ** 2).sum((-1, -2, -3), keepdims=True)); X = nm(c()); h = .04
    for k in range(n): X = nm(X - h * (grad(X, ga, ka) - 2 * K * sum(np.roll(X, s, i) for i in range(3) for s in (1, -1))) / (1 + K) + np.sqrt(h) * .25 * max(0, 1 - 2 * k / n) * c())
    p, v = V(X, ga, ka); lft = (abs(p[0] - 1) < .1) & (abs(p[1] - .5) < .1) & (abs(p[2] - .5) < .1); rgt = (abs(p[1] - 1) < .1) & (abs(p[0] - .5) < .1) & (abs(p[2] - .5) < .1)
    return dict(ga=ga, ka=ka, pull=K, seed=seed, left=float(lft.mean()), right=float(rgt.mean()), P=[float(x.mean()) for x in p], V=float(v.mean()))
if __name__ == "__main__":
    J = [(ga, ka, K, s, 500) for ga, ka in ((.5, 9.), (2., 1.), (2., 20.)) for K in (0., .3) for s in range(3)]
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(run, J))
    for x in R: print({k: np.round(v, 3).tolist() for k, v in x.items()})
    json.dump(R, open("../data/toe_pass13179_cool.json", "w"), indent=1)
