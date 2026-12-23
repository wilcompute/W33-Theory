"""Pass 13104. (a) chance that an entry of the partner matrix equals c q^(k/n), q = exp(-2 pi); (b) sign of the tau/bottom shift from B-L flux broadening of localised modes; (c) spread needed by a three-level potential."""
import json, math, os
from fractions import Fraction as Fr
import numpy as np
FIT = dict(a3=(.2463, .00076), a2=(.01044, .00013), a1=(.0010, .00002), mu=(.00084, .00001))
def grid(coef, dens): return sorted({math.log(c) - 2 * math.pi * float(e) for c in coef for e in {Fr(k, n) for n in dens for k in range(0, 2 * n + 1)}})
def coverage(G, rel, lo=-8., hi=-1.): u = np.linspace(lo, hi, 200001); G = np.array(G); i = np.clip(np.searchsorted(G, u), 1, len(G) - 1); return float(np.mean(np.minimum(abs(u - G[i - 1]), abs(u - G[i])) < rel))
SETS = {"c = 1,2,3; thirds": ([1, 2, 3], [3]), "c = 1/3..3; thirds": ([1/3, 1/2, 2/3, 1, 3/2, 2, 3], [3]), "c = 1/3..3; halves, thirds, quarters": ([1/3, 1/2, 2/3, 1, 3/2, 2, 3], [2, 3, 4]), "c = 1/6..6; up to sixths": ([1/6, 1/4, 1/3, 1/2, 2/3, 3/4, 1, 4/3, 3/2, 2, 3, 4, 6], [1, 2, 3, 4, 6])}
def nome():
    o = {}
    for k, (c, d) in SETS.items():
        G = grid(c, d); o[k] = dict(chance_one=coverage(G, .0031), hits={n: min(abs(math.log(v) - g) for g in G) * v / e for n, (v, e) in FIT.items()})
        o[k]["chance_any_of_4"] = 1 - (1 - o[k]["chance_one"])**4
    return o
def flux(n, p=.5):
    """Couplings of modes localised with width 1 + X n (X = B-L charge), normalisation (1 + X n)^p each; ratio x_e^2/x_d^2 * M_D/M_Delta, needed 1.15"""
    N = lambda *X: math.prod((1 + x * n)**p for x in X); return (N(-1, 0, 1) / N(1/3, 2/3, -1))**2 * N(2/3, -2/3)
if __name__ == "__main__":
    o = dict(nome=nome(), flux={n: flux(n) for n in (.1, .3, .5, .7)}, needed_log_ratio_of_vevs_squared=2 * 12.56)
    for k, v in o.items(): print(k, v)
    json.dump(o, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "toe_pass13104_ideas.json"), "w"), indent=1)
