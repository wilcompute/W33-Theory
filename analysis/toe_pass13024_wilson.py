"""Pass 13024, part 5.  A counting origin for the factor 3?  On a second torus T^2/Z3 take the Wilson line W = exp(2 pi i (B-L)).
(i) W^3 = 1 on 16, 10, 45 (B-L in thirds); (ii) the unbroken subgroup (45 components with W = 1) is the left-right group, the model's
gauge group; (iii) local phase of a bulk component with charge q at fixed point c is exp(2 pi i c q): the lepton-doublet partner
(q = 0) is untwisted at all three fixed points, the coloured partner D (q = +-2/3) only at c = 0.  Equal brane masses at every fixed
point where a component is untwisted would give M_Delta : M_D = 3 : 1.  (iv) The catch: a component twisted at some fixed point has no
zero mode (its lowest mode is at the compactification scale), so D cannot be a light bulk field; list what survives."""
import json, os
from fractions import Fraction as Fr
# (SU3 dim, SU2L dim, SU2R dim, B-L) content
REPS = {"16": [(3, 2, 1, Fr(1, 3)), (3, 1, 2, Fr(-1, 3)), (1, 2, 1, Fr(-1)), (1, 1, 2, Fr(1))],
        "10": [(3, 1, 1, Fr(-2, 3)), (3, 1, 1, Fr(2, 3)), (1, 2, 2, Fr(0))],
        "45": [(8, 1, 1, Fr(0)), (1, 3, 1, Fr(0)), (1, 1, 3, Fr(0)), (1, 1, 1, Fr(0)), (3, 1, 1, Fr(4, 3)), (3, 1, 1, Fr(-4, 3)), (3, 2, 2, Fr(-2, 3)), (3, 2, 2, Fr(2, 3))]}
O = {}
for name, comps in REPS.items():
    dim = sum(a * b * c for a, b, c, q in comps); assert dim == int(name)
    O[name] = {"W^3=1": all((3 * q).denominator == 1 for *_, q in comps), "untwisted dims": sum(a * b * c for a, b, c, q in comps if q.denominator == 1)}
O["unbroken_dim (LR group has 8+3+3+1=15)"] = O["45"]["untwisted dims"]
O["fixed points seen"] = {f"{a}x{b}x{c}, B-L={q}": sum(1 for cc in range(3) if (cc * q).denominator == 1) for a, b, c, q in REPS["10"]}
O["zero mode"] = {k: v == 3 for k, v in O["fixed points seen"].items()}
for k, v in O.items(): print(k, v)
json.dump({k: (v if not isinstance(v, dict) else {kk: (str(vv) if isinstance(vv, Fr) else vv) for kk, vv in v.items()}) for k, v in O.items()}, open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "toe_pass13024_wilson.json"), "w"), indent=1)
