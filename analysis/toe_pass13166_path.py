"""Pass 13166 B: which mirrors must drop out to leave colour, weak force and light?
And: is the tetrahedron the most faithful law among ALL large subgroups of E6?"""
import json, os
from itertools import combinations, permutations
from fractions import Fraction as Fr
from collections import Counter
import numpy as np, sympy as sp
from toe_pass13165_gates import closure, kind, orbits
from clock import labels, branches
from incidence import pentagram, edges
HERE = os.path.dirname(os.path.abspath(__file__))
R = np.array(pentagram()["doubled_E7_roots"], dtype=np.int64); P, C = labels(); w = 2.0 ** (-branches() / 2)


def main():
    out = {}
    # 1. mutation rate of the other families of laws: 27 (one state singled out: SO(10)) and 36 (one mirror pair: SU(6)xSU(2))
    A = closure(R); pos = A[[next(x for x in r if x) > 0 for r in A]]
    root = np.array([(w * [0 if (v @ r == 0 or abs(v @ r) == 8) else 1 for r in R]).sum() for v in pos])
    state = np.array([(w * (P[:, z] != z)).sum() for z in range(27)])
    out["lowest_mutation"] = {"SO(10) (27 ways)": float(state.min()), "SU(6)xSU(2) (36 ways)": float(root.min()), "SU(3)^3 (40 ways)": 0.25}
    # 2. colour + weak = three mirrors: all are Hamiltonian paths of a tetrahedron
    sm = [s for s in combinations(range(10), 3) if kind(closure(R[list(s)])) == "A2+A1"]
    paths = {frozenset(tuple(sorted(e)) for e in zip(p, p[1:])) for t in combinations(range(5), 4) for p in permutations(t)}
    out["colour_and_weak"] = len(sm); out["are_the_paths"] = {frozenset(edges[i] for i in s) for s in sm} == paths; out["paths"] = len(paths)
    # 3. the light charge.  path 1-0-2-3 : colour 01,23 weak 02.  charge = linear function on weights, blind to the path
    ix = {e: i for i, e in enumerate(edges)}
    W = sp.Matrix(C.tolist())                  # weights as their products with the ten roots
    basis = [ix[e] for e in [(0, 1), (2, 3), (0, 2), (1, 3), (0, 3), (1, 2)]]; assert np.linalg.matrix_rank(R[basis]) == 6
    q = sp.symbols("q0:6"); vals = W[:, basis] * sp.Matrix(q)
    def blind(e):                                # same charge on states exchanged by the mirror
        return [vals[z] - vals[int(P[ix[e], z])] for z in range(27) if P[ix[e], z] != z]
    base = blind((0, 1)) + blind((2, 3)) + blind((0, 2))
    n0 = 6 - sp.Matrix([[c.coeff(v) for v in q] for c in map(sp.expand, base)]).rank()
    orb = orbits(P[[ix[(0, 1)], ix[(2, 3)], ix[(0, 2)]]])
    res = []
    for extra in ((0, 3), (1, 2)):               # one mirror of the third force stays unseen by the charge
        sol = sp.solve(base + blind(extra), q, dict=True)[0]; v2 = vals.subs(sol)
        singles = [o[0] for o in orb if len(o) == 1]
        pair = [z for z in singles if int(P[ix[extra], z]) != z]
        s2 = sp.solve(v2[pair[0]], [v for v in q if v2[pair[0]].has(v)], dict=True)[0]
        v3 = v2.subs(s2); one = [z for z in singles if z not in pair][0]
        free = list(v3[one].free_symbols)[0]; y = [sp.nsimplify(x.subs(free, 1)) for x in v3]; y = [Fr(int(x.p), int(x.q)) / Fr(int(y[one].p), int(y[one].q)) for x in y]
        t3 = [Fr(int(c), 2) for c in C[:, ix[(0, 2)]]]
        col = {z: len({z} | {int(P[i, z]) for i in (ix[(0, 1)], ix[(2, 3)])}) for z in range(27)}
        table = Counter((len(o), str(y[o[0]])) for o in orb)
        res.append(dict(unseen_mirror=extra, charges=[[k[0], k[1], n] for k, n in sorted(table.items(), reverse=True)],
                        sin2=float(sum(t * t for t in t3) / (sum(t * t for t in t3) + sum(a * a for a in y))), sum_of_charges=float(sum(y))))
    out["directions_left_for_light"] = int(n0); out["light"] = res
    json.dump(out, open(HERE + "/../data/toe_pass13166_path.json", "w"), indent=1); return out


if __name__ == "__main__":
    print(json.dumps(main(), indent=0, default=str))
