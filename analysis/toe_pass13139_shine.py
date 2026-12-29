"""Pass 13139c: does an atom shine if nobody will ever see it?  Only pairs: an excited place and the others are joined by the even
(half sent, half received) link  (1/2) sqrt(G_i G_j) cos(kr)/(kr); no light of its own, no loss into empty space.
Absorbers: N places at random in a ball (k=1), each with weak link G_a and its own friction g.  An excited emitter in the middle.
Rate at which the emitter loses its excitation, in units of the rate G of an ordinary atom in free space; against opacity
(optical depth) of its surroundings.  Control 'received only': link exp(ikr)/(kr)-type with loss into empty space."""
import json
from multiprocessing import Pool

import numpy as np


def one(a):
    N, R, depth, seed = a
    r = np.random.default_rng([seed, int(100 * depth)])
    x = r.normal(size=(N, 3))
    x *= (R * (r.random(N) + (3.0 / R) ** 3 * (1 - r.random(N))) ** (1 / 3) / np.linalg.norm(x, axis=1))[:, None]
    q = np.linalg.norm(x, axis=1)
    q = np.maximum(q, 3.0)  # free space of radius 3 around the emitter
    x *= (q / np.linalg.norm(x, axis=1))[:, None]
    n = N / (4 / 3 * np.pi * R**3)
    g = 1.0
    Ga = depth / (n * 4 * np.pi * R)  # depth = n sigma R, sigma = 4 pi G_a/g (weak)
    d = np.sqrt(((x[:, None] - x[None]) ** 2).sum(-1))
    np.fill_diagonal(d, 1)
    e = 1e-6  # emitter much slower than absorbers: G = e
    out = []
    for link in ("pairs", "received"):
        f = (lambda y: -0.5 * np.cos(y) / y) if link == "pairs" else (lambda y: -0.5 * np.exp(1j * y) / y)
        M = Ga * f(d) + 0j
        np.fill_diagonal(M, -0.5j * g - (0 if link == "pairs" else 0.5j * Ga))
        v = np.sqrt(Ga) * f(q)
        S = v @ np.linalg.solve(-M, v)
        out.append(float(-2 * S.imag + (1 if link == "received" else 0)))
    return dict(depth=depth, N=N, R=R, seed=seed, G_a=Ga, pairs=out[0], received=out[1], e=e)


if __name__ == "__main__":
    A = [(1400, 16.0, dp, s) for dp in (0.03, 0.1, 0.3, 1.0, 2.0, 4.0) for s in range(8)]
    with Pool(3) as p:
        R = p.map(one, A, chunksize=1)
    json.dump(R, open("../data/toe_pass13139_shine.json", "w"), indent=1)
    for dp in dict.fromkeys(x["depth"] for x in R):
        z = np.array([[x["pairs"], x["received"]] for x in R if x["depth"] == dp])
        print("opacity", dp, "rate, pairs only %.3f +- %.3f" % (z[:, 0].mean(), z[:, 0].std() / 7**0.5), "| received %.3f +- %.3f" % (z[:, 1].mean(), z[:, 1].std() / 7**0.5), flush=True)
