"""Pass 13203 C: which other hidden spaces can carry a recipe of the same kind?  spaces: the five complete intersections with one size (degree d, n + 1 coordinates), folded by a free group of order g.
 recipes A -> B -> C with A from O(-1), O(-2), B from O .. O(3), C from O(1) .. O(4);  c1 = 0, index = 3 g, rank 4 or 5, 0 < c2 <= c2(space).
 left over pairs: at least (sections of A*) - (number of O's) ; wanted zero.  known orders of free groups: quintic 5, 25; (2,4) 2, 4, 8; (3,3) 3, 9; (2,2,3) none known to us, orders listed only as needed; (2,2,2,2) 2, 4, 8, 16, 32."""
import itertools, json
from math import comb
SP = {"quintic": dict(d=5, N=5, c2=10, deg=(5,), g=(5, 25)), "(2,4)": dict(d=8, N=6, c2=7, deg=(2, 4), g=(2, 4, 8)), "(3,3)": dict(d=9, N=6, c2=6, deg=(3, 3), g=(3, 9)), "(2,2,3)": dict(d=12, N=7, c2=5, deg=(2, 2, 3), g=(2, 3, 4, 6, 12)), "(2,2,2,2)": dict(d=16, N=8, c2=4, deg=(2, 2, 2, 2), g=(2, 4, 8, 16, 32))}
def sec(s, k):
    """sections of O(k) on the space, Koszul for complete intersections"""
    t = 0
    for m in range(len(s["deg"]) + 1):
        for c in itertools.combinations(s["deg"], m): j = k - sum(c); t += (-1) ** m * (comb(j + s["N"] - 1, s["N"] - 1) if j >= 0 else 0)
    return t
def scan(s):
    o = []
    for a in itertools.chain.from_iterable(itertools.combinations_with_replacement((1, 2), k) for k in range(0, 3)):
        for c in itertools.chain.from_iterable(itertools.combinations_with_replacement((1, 2, 3, 4), k) for k in range(1, 5)):
            tot = sum(c) - sum(a)
            for rk in (4, 5):
                nb = rk + len(a) + len(c)
                for bp in itertools.chain.from_iterable(itertools.combinations_with_replacement((1, 2, 3), k) for k in range(0, nb + 1)):
                    if sum(bp) != tot: continue
                    z = nb - len(bp); c2 = (sum(x * x for x in a) + sum(x * x for x in c) - sum(x * x for x in bp)) / 2; c3 = (sum(x ** 3 for x in bp) - sum(x ** 3 for x in c) + sum(x ** 3 for x in a)) / 6 * s["d"]
                    if set(bp) & set(c) or c2 <= 0 or c2 > s["c2"] or c3 >= 0 or (-c3) % 3 or -c3 / 3 not in s["g"]: continue
                    if not a and z: continue                                                 # O splits off: unstable
                    if a.count(1) == 1 and len(a) == 1 and z > s["N"]: continue                 # trivial piece
                    left = max(0, sum(sec(s, x) for x in a) - z); o.append(dict(rank=rk, A=[-x for x in a], zeros=z, B=list(bp), C=list(c), c2=c2, group=int(-c3 / 3), left_over=left))
    return o
if __name__ == "__main__":
    out = {}
    for nm, s in SP.items():
        o = scan(s); g = [x for x in o if x["left_over"] == 0]; out[nm] = dict(recipes=len(o), no_left_over=g, all=o); print(nm, len(o), "without left overs", len(g)); [print("   ", x) for x in g]
    json.dump(out, open("../data/toe_pass13203_spaces.json", "w"), indent=1)
