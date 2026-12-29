"""Pass 13125c: regular ticks without a grid.  Particles move at different speeds; each ticks regularly in its OWN time, with its own starting phase.  An event = one tick.
 (1) are longest chains between two points equally long for equal proper time at speeds 0, .6, .8?  k = ticks of one particle inside the interval.
 (2) how irregular may ticks be?  A renewal clock with mean step a and spread s turns the phase by mass*a per tick; coherence decays at mass^2 s^2/(2a)."""
import json, numpy as np
from multiprocessing import Pool
from toe_pass13123_space import chain, inside


def one(j):
    v, k, s = j; r = np.random.default_rng([s, int(100 * v), int(10 * k)]); g = 1 / np.sqrt(1 - v * v); T = g; rho = 3000 / (np.pi / 12); lo = np.array([-T, -T]); hi = np.array([v * T + T, T]); a = 1 / k
    n = r.poisson(rho * a * np.prod(hi - lo)); P = lo + r.random((n, 2)) * (hi - lo); w = r.random(n)**.5 * .9; f = 2 * np.pi * r.random(n); V = np.column_stack([w * np.cos(f), w * np.sin(f)]); G = 1 / np.sqrt(1 - w * w)
    X = []; st = a * G; ph = r.random(n) * st - T
    for q in range(int(2 * T / a) + 2): t = ph + q * st; X.append(np.column_stack([t, P + V * (t - T / 2)[:, None]]))
    X = np.concatenate(X); X = X[(X[:, 0] >= 0) & (X[:, 0] <= T)]; Y = inside(X, np.array([T, v * T, 0.])); return dict(v=v, ticks_per_particle=k, seed=s, events=len(Y), chain=int(chain(Y, False)))


def jitter(sig, m=.05, n=40000, steps=2000, seed=1):
    r = np.random.default_rng(seed); k = r.gamma(1 / sig**2 * steps, sig**2, n); return float(-np.log(abs(np.exp(1j * m * k).mean())) / steps), m**2 * sig**2 / 2          # sum of gamma steps with mean 1


if __name__ == "__main__":
    with Pool(3) as p: R = p.map(one, [(v, k, s) for k in (.2, 1., 5., 20.) for v in (.8, .6, 0.) for s in range(4)], chunksize=1)
    for k in (.2, 1., 5., 20.): print("ticks", k, {v: [round(float(f([r[q] for r in R if r["v"] == v and r["ticks_per_particle"] == k])), 1) for q, f in (("events", np.mean), ("chain", np.mean), ("chain", np.std))] for v in (0., .6, .8)})
    J = [dict(spread=s, measured=a, formula=b) for s in (.05, .1, .2, .4) for a, b in [jitter(s)]]; print(J)
    tp = 5.391e-44; lim = float(np.sqrt(5e-55 / tp)); print("allowed spread at Planck spacing", lim); json.dump(dict(chains=R, jitter=J, allowed_spread_planck=lim), open("data/toe_pass13125_ticks.json", "w"), indent=1)
