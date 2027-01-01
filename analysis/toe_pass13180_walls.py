"""Pass 13180 B: left and right.  Full 27 x 3 numbers per point, law of 13180 A: c|J(x,x,.)|^2 + eta P_F + de <depth> + m2 * (weight in the two coloured blocks).  m2 = 0: E6 acts fully.  m2 > 0: only SU(3)^3 is light.
 path: first height fixed (22); second height (21) -> coloured b -> (12), each leg a quarter turn.  zero pair cost on the whole way means left and right are one vacuum.
 cooling: L^3 box from a random start, same law with m2 = 0, .3 and without coloured numbers.  usage: walls.py"""
import json
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from toe_pass13180_law import d, e, ix
D2 = d.reshape(27, 729)
dep = np.array([0., 1, 2])
def half(X): Z = np.swapaxes(X, -1, -2); return ((Z.real @ D2) + 1j * (Z.imag @ D2)).reshape(X.shape[:-2] + (3, 27, 27))      # [f, k, j] = sum_i d_ikj x_if
def jj(X): return np.swapaxes(half(X) @ X[..., None, :, :], -3, -2)                                                          # [k, f, g]
def parts(X, c, eta, de, m2): W = jj(X); F = np.einsum("...af,...ag->...fg", X, X.conj()); return c * (abs(W) ** 2).sum((-1, -2, -3)), eta * (abs(F) ** 2).sum((-1, -2)), de * ((abs(X) ** 2).sum(-2) @ dep), m2 * (abs(X[..., 9:, :]) ** 2).sum((-1, -2))
def grad(X, c, eta, de, m2):
    Y = half(X); W = Y @ X[..., None, :, :]; g = 4 * c * (np.swapaxes(Y.conj(), -1, -2) @ W).sum(-3); F = np.einsum("...af,...ag->...fg", X.conj(), X); g += 4 * eta * np.einsum("...fg,...af->...ag", F, X) + 2 * de * X * dep; g[..., 9:, :] += 2 * m2 * X[..., 9:, :]; return g
C, ETA, DE = .5, 1., 1.                                                    # x = de/eta = 1: weights 3/4, 1/4, 0
def state(u, v): X = np.zeros((27, 3), complex); X[:, 0] = np.sqrt(.75) * u; X[:, 1] = .5 * v; return X
def path():
    L1, L2, R2 = e[ix(2, 2)], e[ix(2, 1)], e[ix(1, 2)]; j = lambda a, b: np.einsum("ijk,i,j->k", d, a, b); good = [b for b in range(9, 27) if not any(np.any(j(e[b], a)) for a in (L1, L2, R2))]; b = e[good[0]]; V = [[sum(parts(state(L1, np.cos(t) * p + np.sin(t) * q), C, ETA, DE, 0.)) for t in np.linspace(0, np.pi / 2, 41)] for p, q in ((L2, b), (b, R2))]
    direct = [sum(parts(state(L1, np.cos(t) * L2 + np.sin(t) * R2), C, ETA, DE, 0.)) for t in np.linspace(0, np.pi / 2, 41)]; return dict(coloured_choices=len(good), rise_on_coloured_path=float(np.ptp(V)), rise_on_direct_path=float(max(direct) - direct[0]), rise_with_m2="m2 * p2 = m2/4")
def cool(a):
    m2, colour, seed = a; r = np.random.default_rng(seed); l = 8; n = 1500; c = lambda: (r.normal(size=(l, l, l, 27, 3)) + 1j * r.normal(size=(l, l, l, 27, 3))); cut = lambda X: X if colour else np.concatenate([X[..., :9, :], 0 * X[..., 9:, :]], -2); nm = lambda X: X / np.sqrt((abs(X) ** 2).sum((-1, -2), keepdims=True)); X = nm(cut(c())); h = .04; Kp = .5; out = []
    nb = lambda X: sum(np.roll(X, s, i) for i in range(3) for s in (1, -1))
    for k in range(n):
        X = nm(X - h * cut(grad(X, C, ETA, DE, m2) - 2 * Kp * nb(X)) / 2 + cut(np.sqrt(h) * .12 * max(0, 1 - 3 * k / n) * c()))
        if k % 150 == 149: Y = X[..., :9, :].reshape(l, l, l, 3, 3, 3); w = (abs(Y) ** 2).sum((-1, -2, -3)); PL, PR = ((abs(np.einsum(s, Y, Y.conj())) ** 2).sum((-1, -2)) / w ** 2 for s in ("...abf,...cbf->...ac", "...abf,...acf->...bc")); gr = Kp * (6 - np.einsum("...af,...af->...", X.conj(), nb(X)).real); out.append([k + 1, float(((PL > .95) & (PR < .9)).mean()), float(((PR > .95) & (PL < .9)).mean()), float(gr.mean()), float(1 - w.mean())])
    v = sum(parts(X, C, ETA, DE, m2)); return dict(m2=m2, colour=colour, seed=seed, run=out, law_energy=float(v.mean()), pair_cost=float(parts(X, C, ETA, DE, m2)[0].mean()), third_family=float((abs(X[..., 2]) ** 2).sum(-1).mean()))
if __name__ == "__main__":
    o = dict(path=path(), lowest=float(sum(parts(state(e[8], e[7]), C, ETA, DE, 0.)))); print(o, flush=True); A = [(0., 1, 0), (0., 1, 1), (.3, 1, 0), (.3, 1, 1), (0., 0, 0), (0., 0, 1)]
    with ProcessPoolExecutor(6) as ex: o["cool"] = list(ex.map(cool, A))
    for z in o["cool"]: print(z["m2"], z["colour"], z["seed"], np.round(z["run"][-1], 4), np.round(z["run"][4], 4), z["law_energy"], z["pair_cost"], z["third_family"])
    json.dump(o, open("../data/toe_pass13180_walls.json", "w"), indent=1, default=float)
