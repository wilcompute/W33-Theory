r"""Pass 12842b -- the full collineation group of W(3,3) is PGSp(4,3) (order 51,840): the similitude diag(1,1,-1,-1)
(multiplier -1) preserves the symplectic polarity but is not in PSp(4,3).  Which PSp-orbits of tilings does it merge?"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
exec(open(os.path.join(HERE, "explore_pass12841c_dump_apartments.py")).read().split("with open")[0])
d = json.load(open(os.path.join(ROOT, "data", "explore_pass12842_tiling_orbits_hard_flips.json")))
pid = {p: i for i, p in enumerate(pts)}
def norm(v):
    f = next(x for x in v if x); inv = 1 if f == 1 else 2
    return tuple((x * inv) % 3 for x in v)
sim = [pid[norm((x[0], x[1], (-x[2]) % 3, (-x[3]) % 3))] for x in pts]
assert all((om(pts[sim[a]], pts[sim[b]]) == 0) == (om(pts[a], pts[b]) == 0) for a in range(40) for b in range(40))  # collinearity preserved
M = [[1,0,0,0],[0,1,0,0],[0,0,2,0],[0,0,0,2]]
assert all(om([sum(M[i][j]*u[j] for j in range(4)) % 3 for i in range(4)], [sum(M[i][j]*v[j] for j in range(4)) % 3 for i in range(4)]) == (-om(u, v)) % 3 for u in pts for v in pts)  # multiplier -1
lineset = {L: i for i, L in enumerate(lines)}
lsim = [lineset[frozenset(sim[p] for p in L)] for L in lines]
apkey = {(frozenset(flags[e][0] for e in c), frozenset(flags[e][1] for e in c)): k for k, c in enumerate(octs)}
apsim = [apkey[(frozenset(sim[flags[e][0]] for e in c), frozenset(lsim[flags[e][1]] for e in c))] for c in octs]
til = [tuple(sorted(map(int, l.split()))) for l in open(sys.argv[1])]
# orbit label of each tiling: recompute PSp orbits via the representatives' orbit membership requires the union-find;
# instead label tilings by an invariant-free method: rebuild union-find with transvections + similitude and compare counts
exec(open(os.path.join(HERE, "explore_pass12842_tiling_orbits_hard_flips.py")).read().split("# group order check")[0].split("res = {}")[1].replace("exec(src)", ""))
idx = {t: i for i, t in enumerate(til)}
def orbits(gens_ap):
    parent = list(range(len(til)))
    def find(a):
        while parent[a] != a: parent[a] = parent[parent[a]]; a = parent[a]
        return a
    for ag in gens_ap:
        for i, t in enumerate(til):
            j = idx[tuple(sorted(ag[k] for k in t))]; a, b = find(i), find(j)
            if a != b: parent[a] = b
    sizes = {}
    for i in range(len(til)): r = find(i); sizes[r] = sizes.get(r, 0) + 1
    return sorted(sizes.values())
full = orbits(agens + [apsim])
out = dict(full_group_order=51840, n_orbits_PGSp=len(full), orbit_sizes_PGSp=full,
           stabiliser_orders_PGSp=[51840 // s for s in full])
print(out)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12842b_similitude_merge.json"), "w"), indent=1)
