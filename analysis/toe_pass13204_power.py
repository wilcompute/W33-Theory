"""Pass 13204 J: exact powers.  for fixed random numbers the knob is turned from 30 to 3000 on the SAME space (only two terms of F shrink, everything else is drawn with the same dice).  slope of log(charm/top)."""
import json
import numpy as np
import toe_pass13204_charm as C
K = (30, 100, 300, 1000, 3000); o = []
for i in range(40):
    y = [C.up((1 / k, 1, 1 / k, 1, 1, 1, 1), i)[0] for k in K]; o.append(dict(seed=i, ct=y, slope=float(np.polyfit(np.log(K), np.log(y), 1)[0]), times=float(y[-1] * K[-1])))
s = [x["slope"] for x in o]; print("slope", min(s), np.median(s), max(s), "ct*k quartiles", np.quantile([x["times"] for x in o], (.1, .25, .5, .75, .9))); json.dump(o, open("../data/toe_pass13204_power.json", "w"), indent=1)
