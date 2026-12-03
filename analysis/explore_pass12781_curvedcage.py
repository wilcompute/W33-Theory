r"""Pass 12781 (3): static caging on curved lattices.  In the 3-sublattice realisation a link is caged iff its endpoints sit in different
stabilizer sectors, so the best fraction of caged links on a triangulation is its max-3-cut, and the cost of curvature defects is the
minimum number of monochromatic (uncaged) links over all sector assignments.  Conjecture tested: min uncaged = (#odd-degree vertices)/2
(the uncaged links form a T-join pairing the odd vertices, i.e. the non-Z3 curvature defects).  Brute force over all 3^N labellings for the
icosahedron and random sphere triangulations up to N = 12.
usage: py -3 analysis/explore_pass12781_curvedcage.py"""
import json, os, random, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
G = {"__file__": os.path.join(HERE, "explore_pass12781_z3curvature.py"), "__name__": "z"}
exec(open(os.path.join(HERE, "explore_pass12781_z3curvature.py"), encoding="utf-8").read().split("rng = random.Random")[0], G)
edges_of, deg, flip, split_face, OCTA = G["edges_of"], G["deg"], G["flip"], G["split_face"], G["OCTA"]
ICOSA = [(0,1,2),(0,2,3),(0,3,4),(0,4,5),(0,5,1),(1,6,2),(2,7,3),(3,8,4),(4,9,5),(5,10,1),(6,7,2),(7,8,3),(8,9,4),(9,10,5),(10,6,1),
         (11,7,6),(11,8,7),(11,9,8),(11,10,9),(11,6,10)]


def min_uncaged(F):
    E = [tuple(sorted(e)) for e in edges_of(F)]; V = sorted({v for e in E for v in e}); idx = {v: i for i, v in enumerate(V)}
    a = np.array([idx[e[0]] for e in E]); b = np.array([idx[e[1]] for e in E]); N = len(V)
    best = len(E)
    for chunk in range(3 ** max(0, N - 9)):
        hi = [(chunk // 3 ** j) % 3 for j in range(max(0, N - 9))]
        lo = np.indices([3] * min(9, N)).reshape(min(9, N), -1).T
        Lab = np.hstack([np.tile(hi, (lo.shape[0], 1)), lo]) if N > 9 else lo
        mono = (Lab[:, a] == Lab[:, b]).sum(1); best = min(best, int(mono.min()))
    return best, len(E)


rows = []
for name, F in (("octahedron", OCTA), ("icosahedron", ICOSA)):
    m, ne = min_uncaged(F); odd = sum(1 for d in deg(F).values() if d % 2)
    rows.append(dict(name=name, N=len(deg(F)), edges=ne, odd_vertices=odd, min_uncaged=m)); print(rows[-1], flush=True)
rng = random.Random(7)
for trial in range(60):
    F = list(OCTA)
    for _ in range(rng.randint(0, 6)): F = split_face(F, rng)
    for _ in range(rng.randint(0, 25)): F = flip(F, rng)
    m, ne = min_uncaged(F); odd = sum(1 for d in deg(F).values() if d % 2)
    rows.append(dict(name=f"random{trial}", N=len(deg(F)), edges=ne, odd_vertices=odd, min_uncaged=m))
ok = all(r["min_uncaged"] == r["odd_vertices"] // 2 for r in rows)
print("conjecture min_uncaged = odd/2 holds on all", len(rows), ":", ok, flush=True)
print("counterexamples:", [r for r in rows if r["min_uncaged"] != r["odd_vertices"] // 2][:5], flush=True)
json.dump(dict(rows=rows, conjecture_holds=ok), open(os.path.join(ROOT, "data", "explore_pass12781_curvedcage.json"), "w"), indent=1)
