"""Pass 13198 H: where can a recipe of the type  O(-1) -> O^(n+1) + O(k) -> O(k+1)  live?  X: complete intersection in P^n with one size, folded by a free group of order G.
 index = - deg k(k+1)/2 = -3 G;  the sum of the n+1 coordinates must carry the group itself, so G divides the number of sections n+1 of O(1);  rank n at most 5."""
import json
from math import prod
CY = {"quintic": (4, (5,)), "two cubics": (5, (3, 3)), "quadric and quartic": (5, (2, 4)), "two quadrics and a cubic": (6, (2, 2, 3)), "four quadrics": (7, (2, 2, 2, 2))}
def scan(): return [dict(space=s, k=k, group=prod(d) * k * (k + 1) // 6, rank=n, divides=(n + 1) % (prod(d) * k * (k + 1) // 6) == 0, c2=k + 1) for s, (n, d) in CY.items() for k in range(1, 7) if prod(d) * k * (k + 1) % 6 == 0]
if __name__ == "__main__":
    o = scan(); [print(x) for x in o if x["divides"]]; json.dump(o, open("../data/toe_pass13198_wide.json", "w"), indent=1)
