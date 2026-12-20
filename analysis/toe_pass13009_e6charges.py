"""Pass 13009, part 6.  Can one E6 direction give S the factor 1 : 3 for down : charged lepton?  Charges of the singlet partners (as left-handed conjugates) when they sit in the 16, or of the triplet/doublet partners in the 10, under simple SM-invariant directions."""
import json, os
from fractions import Fraction as F
T = {"16: u^c, d^c, e^c": dict(Y=(F(-2, 3), F(1, 3), F(1)), T3R=(F(-1, 2), F(1, 2), F(1, 2)), BL=(F(-1, 3), F(-1, 3), F(1)), chi=(F(-1), F(3), F(-1)), psi=(F(1), F(1), F(1))), "10: -, D^c, L": dict(Y=(None, F(1, 3), F(-1, 2)), T3R=(None, F(0), F(-1, 2)), BL=(None, F(2, 3), F(0)), chi=(None, F(-2), F(-2)), psi=(None, F(-2), F(-2)))}
out = {}
for k, v in T.items():
    for n, q in v.items(): r = None if q[1] == 0 else q[2] / q[1]; u = None if q[0] is None or q[1] == 0 else q[0] / q[1]; out[f"{k} {n}"] = [str(r), str(u)]; print(k, n, "lepton/down", r, " up/down", u)
print("A needs up 0, lepton/down +-1: in the 16 this is 1/2 + T3R:", [F(1, 2) + t for t in T["16: u^c, d^c, e^c"]["T3R"]], "; in the 10 any of chi, psi, or the 27 singlet")
json.dump(out, open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "toe_pass13009_e6charges.json"), "w"), indent=1)
