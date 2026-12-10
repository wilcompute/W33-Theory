r"""Pass 12815b -- minimal hypercharge level for a Standard-Model generation made of E8 roots (untwisted states).

All orthogonal A2 + A1 root subsystems of E8 are Weyl-conjugate (A2 has commutant E6, all A1 in E6 are conjugate), so the
commutant is SU(6) and 248 = (8,1,1)+(1,3,1)+(1,1,35)+(3,2,6b)+(3,1,15)+(1,2,20)+c.c.  A hypercharge orthogonal to colour
and weak lies in the SU(6) Cartan: Y = diag(y_1..y_6), sum y = 0, and k_Y = 2|Y|^2 = 2 sum y_i^2.  Charges:
  Q in (3,2,6b) or c.c.: -+y_a = 1/6 ;   u^c, d^c in (3b,1,15b) or (3,1,15): -+(y_b + y_c) ;  L in (1,2,20): +-(y_i+y_j+y_k);
  e^c in (1,1,35): y_i - y_j.
Exhaustive search over index assignments and conjugation signs; minimal-norm solution of the linear system each time.
Also reports whether k_Y = 4/3 is attainable (the solution set is affine; 4/3 is attainable iff min <= 4/3 and the
affine set has positive dimension or min = 4/3).
"""
import itertools, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
idx = range(6)
pairs = list(itertools.combinations(idx, 2)); triples = list(itertools.combinations(idx, 3))
best = []; seen = 0
def row(ids, s=1.0):
    r = np.zeros(6); r[list(ids)] = s; return r
for (b, c) in pairs:                                   # u^c pair
    for (d_, e) in pairs:                              # d^c pair
        for t in triples:                              # L triple
            for (i, j) in itertools.permutations(idx, 2):   # e^c
                for su, sd, sl in itertools.product((1, -1), repeat=3):
                    A = [row([0]), row([b, c], su), row([d_, e], sd), row(t, sl), row([i]) - row([j]), np.ones(6)]
                    rhs = [1 / 6, -2 / 3, 1 / 3, -1 / 2, 1.0, 0.0]          # Q fixed to y_0 = 1/6 by S6 and Y -> -Y symmetry
                    A = np.array(A); rhs = np.array(rhs)
                    y, *_ = np.linalg.lstsq(A, rhs, rcond=None)
                    if np.max(np.abs(A @ y - rhs)) > 1e-9: continue
                    seen += 1
                    k = 2 * float(y @ y); rank = np.linalg.matrix_rank(A)
                    best.append((k, 6 - rank, tuple(np.round(y, 6)), (b, c, d_, e, t, i, j, su, sd, sl)))
best.sort(key=lambda x: x[0])
kmin = best[0][0]
res = dict(consistent_assignments=seen, kY_min=kmin, kY_min_solution=list(best[0][2]), free_dims_at_min=int(best[0][1]),
           attains_4_3=bool(any(abs(k - 4 / 3) < 1e-9 or (k < 4 / 3 and fd > 0) for k, fd, _, _ in best)),
           lowest_distinct=sorted({round(k, 6) for k, *_ in best})[:12])
# does the standard SU(5) value appear?
res["contains_5_3"] = any(abs(k - 5 / 3) < 1e-9 for k, *_ in best)
print(json.dumps(res, indent=1, default=float))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12815_e8_hypercharge.json"), "w"), indent=1, default=float)
