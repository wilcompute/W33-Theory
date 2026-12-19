"""Pass 12997: tension scan of the flux 5 -> 3 bounce and the slope check dB/dt = 2 pi^2 a^3 T0 exp(-4 s)."""
import json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
from toe_pass12997_decay import T0, bounce
if __name__ == "__main__":
    r = {t: bounce(3, t) for t in (.99, 1., 1.01, .7, .65, .5, .3, .2)}; b = r[1.][0]
    print("slope", (r[1.01][0]["B"] - r[.99][0]["B"]) / .02, "expected", 2 * math.pi ** 2 * b["a_wall"] ** 3 * T0 * math.exp(-4 * b["s_wall"]))
    json.dump({str(k): v for k, v in r.items()}, open(os.path.join(ROOT, "data", "toe_pass12997_decay_scan.json"), "w"), indent=1)
