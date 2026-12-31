"""Pass 13171 E: where does the steep price for long ways come from?  In H = Q^2 no single exchange ever acts: only PAIRS with a common place do (Q alone is odd).
Odds of a pair = product of the two odds.  Do pairs choose SU(3)^3 more often than singles?  (sharp clock, 13170's trees, 13170's price units)
 single  : as in 13170            pair : the act is s_e s_f, e and f share a place; two acts are told apart by their two lengths.
 m-fold  : odds^m (an act that must succeed m times in a row)."""
import json, sys
from collections import Counter
from itertools import combinations
import numpy as np
from toe_pass13170_blur import P, FAM, tree, winner, SAME, KEEP
from incidence import edges
n = P.shape[1]; PR = [(a, b) for a, b in combinations(range(10), 2) if set(edges[a]) & set(edges[b])]; A = np.array(PR); C = np.array([P[a][P[b]] for a, b in PR]); COM = float(np.mean([np.array_equal(P[a][P[b]], P[b][P[a]]) for a, b in PR]))
S2 = np.stack([(C[i] == C[j]) for i in range(len(PR)) for j in range(len(PR))]).reshape(len(PR), len(PR), n).astype(np.float32); K2 = (C == np.arange(n)).T.astype(float)


def pair_winner(age, unit, b=.01):
    w = 2.0 ** (-2 * (age[A[:, 0]] + age[A[:, 1]]) / unit); w /= w.sum(); u = np.sort(age[A], 1); d2 = ((u[:, None] - u[None]) ** 2).sum(-1) * 4
    G = np.sqrt(np.outer(w, w)) * np.exp(-.5 * d2 / b ** 2); tot = np.einsum("ab,abz->z", G, S2); kept = np.einsum("za,ab,zb->z", K2, G, K2); mu = 1 - kept / tot; return FAM[np.nonzero(mu < mu.min() + 1e-7)[0][0]]


if __name__ == "__main__":
    r = np.random.default_rng(1); T = [tree(r) for _ in range(600)]; f41 = [k == 1 for _, k in T]; rows = []; print("pairs commute:", COM, len(PR))
    for unit in (.3, 1, 3):
        for name, w in [("single x%d" % m, (lambda a, m=m: winner(a, unit / m, .01, False)[0])) for m in (1, 2, 4, 8)] + [("pair", lambda a: pair_winner(a, unit)), ("pair x4", lambda a: pair_winner(a, unit / 4))]:
            x = np.array([w(a) for a, _ in T]); q = dict(unit=unit, act=name, SU3=float((x == 0).mean()), SU6=float((x == 1).mean()), SO10=float((x == 2).mean()), SU3_given_41=float((x[f41] == 0).mean()), SO10_given_32=float((x[~np.array(f41)] == 2).mean())); rows.append(q); print({k: round(v, 2) if type(v) == float else v for k, v in q.items()})
    json.dump(dict(commute=COM, rows=rows), open("../data/toe_pass13171_steep.json", "w"), indent=1)
