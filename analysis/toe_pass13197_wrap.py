"""Pass 13197 G: how large can wrapped strings be?  one size t (area of a line in string units, factor 2 pi in the exponent).
 heterotic relation: 1/alpha = V / (gs^2) * c with V = 5 t^3 / 6 / 5 on the folded quintic (volume of the fold in units (2 pi sqrt(alpha'))^6), alpha = gs^2 / (2 V) up to order one; gs <= 1 asked.
 bottom needs y_b about 0.005 to 0.5 (tan beta 1 to 50);  third order proton couplings need |l' l''| < 1e-27 (m / 100 GeV)^2."""
import json
import numpy as np
V = lambda t: t ** 3 / 6; W = lambda t: float(np.exp(-2 * np.pi * t))
if __name__ == "__main__":
    o = dict(table=[dict(t=t, size=W(t), gs=float(np.sqrt(2 * V(t) / 25))) for t in (.5, 1, 2, 3, 4, 4.2, 5)])
    o["t_for_bottom"] = [float(-np.log(y) / 2 / np.pi) for y in (.005, .5)]; o["t_for_gs1"] = float((6 * 25 / 2) ** (1 / 3))
    o["proton"] = [dict(m=m, each_below=float(np.sqrt(1e-27) * m / 100), t_above=float(-np.log(np.sqrt(1e-27) * m / 100) / 2 / np.pi)) for m in (1e3, 3e3, 3.5e4, 1e5)]
    print(json.dumps(o, indent=0)); json.dump(o, open("../data/toe_pass13197_wrap.json", "w"), indent=1)
