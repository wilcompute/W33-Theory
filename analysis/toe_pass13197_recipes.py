"""Pass 13197 I: every recipe  A -> B -> C  with A from O(-1), O(-2) (at most 3), B from O..O(3) (at most 13), C from O(1)..O(4) (at most 5) on the quintic / Z5: c1 = 0, three families, curvature 1..10, rank 4 or 5.
 anti families h1(V*) >= sections of A* minus number of O's.  a recipe with O(-1) once and six or more O's splits off a trivial piece; one without A and with O's is unstable."""
import itertools, json
from collections import Counter
from math import comb
def ms(v, n): return [c for k in range(n + 1) for c in itertools.combinations_with_replacement(v, k)]
def main():
    ix = {}; o = []
    for b in ms((0, 1, 2, 3), 13): ix.setdefault((len(b), sum(b), sum(x * x for x in b), sum(x ** 3 for x in b)), []).append(b)
    for rk in (4, 5):
        for a in ms((-1, -2), 3):
            for c in ms((1, 2, 3, 4), 5)[1:]:
                for c2 in range(1, 11):
                    for b in ix.get((rk + len(a) + len(c), sum(a) + sum(c), sum(x * x for x in a + c) - 2 * c2, sum(x ** 3 for x in a + c) - 18), []):
                        if set(b) & set(c): continue
                        z = b.count(0); need = sum(comb(4 - x, 4) for x in a); o.append(dict(rank=rk, c2=c2, A=a, B={str(k): v for k, v in Counter(b).items()}, C=c, anti=max(0, need - z), usable=bool(a) and z <= need or not z))
    return o
if __name__ == "__main__":
    o = main(); u = [r for r in o if r["usable"]]; print(len(o), len(u)); [print(r) for r in sorted(u, key=lambda r: r["anti"])[:8]]; json.dump(o, open("../data/toe_pass13197_recipes.json", "w"), indent=1)
