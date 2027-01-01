"""Pass 13188 D: how many carrier-type particles (78) with spin does the circle need to hold N sets of 27 in the right turn?  E6 alone, contact at ratio 1 (13186).  spin states a = 4, 8, ...; right = 12 forces and only the quark nine light.  one E8 parent in ten dimensions supplies a = 8."""
import json
from concurrent.futures import ProcessPoolExecutor
import toe_pass13186_full as F
if __name__ == "__main__":
    J = [(float(a), 4. * N, 1, .0046, 1.04, 14) for N in (3, 4, 5) for a in range(8, 29, 4)]
    with ProcessPoolExecutor(6) as ex: R = list(ex.map(F.job, J))
    o = [dict(sets=int(z["b"] // 4), a=int(z["a"]), forces=z["forces_with_heights"], turn=z["forces"], light=z["light"], touched=z["light_touched"], right=z["forces_with_heights"] == 12 and z["light"] == 9 and z["light_touched"] == 3, hits=z["hits"]) for z in R]; [print(z) for z in o]; json.dump(o, open("../data/toe_pass13188_need.json", "w"), indent=1)
