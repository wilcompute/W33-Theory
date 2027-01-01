"""Pass 13188 E: rule: the turn to three SU(3) wins iff net carrier type u = a - 3 exceeds net matter type q = 4 N - 2 ns.  reason at order three: E = 2 x 9 kinds of turn ... tested here against full minimisation on cases not used to find the rule.
 exact part: order three turns of E6 have (trace 78, trace 27) listed below; the first step energy is u t78 + q Re t27."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import toe_pass13186_full as F
if __name__ == "__main__":
    J = [(16., 16., 2, .0046, 1.04, 14), (16., 16., 1, .0046, 1.04, 14), (12., 16., 4, .0046, 1.04, 14), (12., 16., 3, .0046, 1.04, 14), (8., 8., 2, .0046, 1.04, 14), (8., 8., 1, .0046, 1.04, 14), (8., 16., 6, .0046, 1.04, 14), (8., 16., 5, .0046, 1.04, 14), (28., 24., 1, .0046, 1.04, 14), (24., 24., 1, .0046, 1.04, 14)]
    with ProcessPoolExecutor(6) as ex: R = list(ex.map(F.job, J))
    o = [dict(a=z["a"], sets=z["b"] / 4, spinless=z["ns"], u=z["a"] - 3, q=z["b"] - 2 * z["ns"], predicted=z["a"] - 3 > z["b"] - 2 * z["ns"], forces=z["forces_with_heights"], turn=z["forces"], light=z["light"], touched=z["light_touched"], right=z["forces_with_heights"] == 12 and z["light"] == 9 and z["light_touched"] == 3) for z in R]; n = json.load(open("../data/toe_pass13188_need.json")); agree = sum(z["right"] == (z["a"] - 3 > 4 * z["sets"] - 2) for z in n); [print(z) for z in o]; print("earlier table", agree, "of", len(n), "new", sum(z["right"] == z["predicted"] for z in o), "of", len(o)); json.dump(dict(new=o, agree_table=agree, table=len(n)), open("../data/toe_pass13188_rule.json", "w"), indent=1)
