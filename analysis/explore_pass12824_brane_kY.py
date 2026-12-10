r"""Pass 12824d -- intersecting-brane hypercharge embeddings with k_Y = 4/3 (sin^2 theta_W = 3/7 at alpha_2 = alpha_3)?
Four-stack quiver U(3)_a x [U(2)_b or Sp(1)_b] x U(1)_c x U(1)_d, Y = c_a Q_a + c_b Q_b + c_c Q_c + c_d Q_d.
Open strings give bifundamentals (N_x, Nbar_y) or (N_x, N_y) with charges (+-1, +-1) under the two U(1)s, and
antisymmetric/symmetric reps of one stack with charge +-2.  Each SM field must be realisable:
   Q  = (3,2):          c_a + s c_b                      (s = +-1; Sp(1): c_b = 0)
   u^c, d^c = (3bar,1): -c_a + s c_x (x in c,d)  or  antisym of U(3): 2 c_a  (3bar of U(3) as Lambda^2 3)
   L  = (1,2):          s c_b + t c_x
   e^c = (1,1):         s c_x + t c_y (x != y),  or 2 c_x (sym/antisym of a U(1): charge 2)
With equal couplings on all stacks, k_Y = sum_x 2 N_x c_x^2  (Tr Q_x^2 = N_x vs Tr T^2 = 1/2).  Enumerate c in sixths.
"""
import itertools, json, os
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
grid = [F(k, 6) for k in range(-6, 7)]
found = {}
for sp1 in (False, True):
    for ca, cb, cc, cd in itertools.product(grid, grid if not sp1 else [F(0)], grid, grid):
        U1 = {"c": cc, "d": cd}
        signs = (1, -1)
        okQ = any(ca + s * cb == F(1, 6) for s in signs)
        def tc(target):   # (3bar,1) charges
            return any(-ca + s * U1[x] == target for s in signs for x in U1) or 2 * ca == target
        okU = tc(F(-2, 3)); okD = tc(F(1, 3))
        okL = any(s * cb + t * U1[x] == F(-1, 2) for s in signs for t in signs for x in U1) or (sp1 and any(t * U1[x] == F(-1, 2) for t in signs for x in U1))
        okE = any(s * cc + t * cd == 1 for s in signs for t in signs) or any(2 * U1[x] * s == 1 for x in U1 for s in signs)
        if okQ and okU and okD and okL and okE:
            kY = 2 * 3 * ca ** 2 + (0 if sp1 else 2 * 2 * cb ** 2) + 2 * cc ** 2 + 2 * cd ** 2
            found.setdefault(str(kY), []).append(dict(Sp1=sp1, c=[str(x) for x in (ca, cb, cc, cd)]))
ks = sorted(found, key=lambda s: F(s))
res = dict(kY_values=ks[:20], has_4_3="4/3" in found, examples_4_3=found.get("4/3", [])[:6],
           has_5_3="5/3" in found, n_embeddings=sum(len(v) for v in found.values()))
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12824_brane_kY.json"), "w"), indent=1)
