"""Pass 13190 D2: is the small height allowed?  the complete alignment test of 13189 (all mirror images) at the contact that belongs to h = 2e15 to 6e15 GeV and M = 6e16, 1e17; then masses and strengths from the relaxed state itself (not rescaled), one and two loops."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import toe_pass13186_full as F
import toe_pass13189_label as B
import toe_pass13189_orbit as O
import toe_pass13190_strength as S
def run(z):
    x, M, hs = z; iR = M / .207; ms = [4 * np.pi / 36 * 2 * np.pi * h ** 2 * 9 / 7 / iR ** 2 for h in hs]; out = []
    for h, r in zip(hs, O.job((x, ms, 1))):
        b = r["best"][0]; c = dict(x=x, M=M, h=h, cost=r["cost"], forces=b["forces"], light=b["light"], touched=b["touched"], gap=r["best"][1]["energy"] - b["energy"], second_forces=r["best"][1]["forces"], t=b["t"])
        if b["forces"] == 12 and b["light"] == [0, 0, 9]:
            for L in (1, 2): v, q = S.world(dict(t=b["t"], X=[x, -x, 0.]), M, 1., L); c["miss%d" % L] = float(np.ptp(v)); c["inverse%d" % L] = v.tolist(); c.update(q)
        out.append(c)
    return out
if __name__ == "__main__":
    J = [(x, M, (2e15, 3e15, 4e15, 6e15)) for x in (.38, .39, .4, .41, .42) for M in (6e16, 1.04e17)]
    with ProcessPoolExecutor(6) as ex: o = sum(ex.map(run, J), [])
    for z in o: print("x %.2f M %.1e h %.0e cost %.1e" % (z["x"], z["M"], z["h"], z["cost"]), z["forces"], z["light"], z["touched"], "gap %.1e" % z["gap"], z.get("miss1") and "miss %.2f %.2f Q %.1e D %.1e" % (z["miss1"], z["miss2"], z["Q"], z["D"]))
    json.dump(o, open("../data/toe_pass13190_electric.json", "w"), indent=1)
