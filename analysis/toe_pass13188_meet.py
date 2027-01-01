"""Pass 13188 F: worlds allowed by the rule (a, sets, spinless): for which ratio do the strengths meet, and heavy masses at ratio 1."""
import json
import numpy as np
import toe_pass13186_shift as S
if __name__ == "__main__":
    o = []; L = np.linspace(.502, 3, 500)
    for a, N, ns in ((24, 4, 1), (20, 4, 1), (16, 4, 2), (12, 4, 4), (8, 4, 6), (8, 2, 2)):
        m = np.array([np.ptp(S.world(N, a, ns, l)["inverse"]) for l in L]); ok = m < .5; w = []; on = False
        for k in range(len(L)):
            if ok[k] and not on: w.append([float(L[k]), float(L[k])])
            if ok[k]: w[-1][1] = float(L[k])
            on = ok[k]
        x = S.world(N, a, ns, 1.); o.append(dict(a=a, sets=N, spinless=ns, windows=w, miss_at_one=float(np.ptp(x["inverse"])), Q_GeV=x["Q_GeV"], D_GeV=x["D_GeV"], stiff=x["stiff"])); print(o[-1])
    json.dump(o, open("../data/toe_pass13188_meet.json", "w"), indent=1)
