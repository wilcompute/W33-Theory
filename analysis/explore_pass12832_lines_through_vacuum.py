r"""Pass 12832 -- the group acting on the four lines through the vacuum point of W(3,3), and what a flag choice leaves.
Point stabiliser P (order 1296) of p in Sp(4,3) permutes the 4 lines through p (a PG(1,3)).  Compute the induced
permutation group (order, structure) and the image of the flag stabiliser B.  Expected: PSL(2,3) = A4 (order 12),
flag -> Z3.  Also the 1+3 decomposition of the permutation character.
"""
import json, os
from collections import Counter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12827_steinberg.py")).read().split("res = dict(group_order=len(G))")[0]
exec(src)
p0 = 0
Lp = [i for i, L in enumerate(lines) if pts[p0] in L]
assert len(Lp) == 4
images = set(); flag_images = set()
for M in G:
    pp = [pidx[norm(M @ np.array(v))] for v in pts]
    if pp[p0] != p0: continue
    lp = [lidx[frozenset(pts[pp[pidx[x]]] for x in lines[l])] for l in Lp]
    perm = tuple(Lp.index(x) for x in lp)
    images.add(perm)
    if perm[0] == 0: flag_images.add(perm)
def sign(pm):
    s = 1; pm = list(pm)
    for i in range(len(pm)):
        for j in range(i + 1, len(pm)):
            if pm[i] > pm[j]: s = -s
    return s
def order(pm):
    e = tuple(range(len(pm))); x = pm; n = 1
    while x != e: x = tuple(pm[i] for i in x); n += 1
    return n
res = dict(lines_through_p=len(Lp), induced_group_order=len(images),
           all_even=all(sign(x) == 1 for x in images),
           element_orders=dict(Counter(order(x) for x in images)),
           flag_residual_order=len(flag_images), flag_residual_element_orders=dict(Counter(order(x) for x in flag_images)))
res["identification"] = "A4 = PSL(2,3)" if (len(images) == 12 and res["all_even"]) else "other"
# permutation character on 4 points = 1 + 3 (3 = A4 triplet)
fix = Counter(sum(1 for i, j in enumerate(x) if i == j) for x in images)
res["permutation_character_inner_product_with_itself"] = sum(c * f * f for f, c in fix.items()) / len(images)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12832_lines_through_vacuum.json"), "w"), indent=1)
