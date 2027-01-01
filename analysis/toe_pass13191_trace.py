"""Pass 13191 E: what do the heavy quarks leave behind?  mass 1.6e13 to 1e14 GeV, decay coupling y.  hot start: do they ever dominate, how hot is the world after they decay, where is the bend in the gravitational waves, how much are older waves and older relics thinned?"""
import json
import numpy as np
MP = 2.435e18; g = 106.75; H = lambda T: np.pi * np.sqrt(g / 90) * T * T / MP; o = []
for M in (1.65e13, 1e14):
    al = 1 / 33.; x = 20.; sv = np.pi * al ** 2 / M ** 2; Y = 3.79 * x / (g ** .5 * 5.01 * MP * M * sv); Yr = .28 * 48 * .75 / g; Y = min(Y, Yr)
    Tdom = 4 / 3 * M * Y
    for y in (1e-6, 1e-5, 1e-4, 1e-3): G = y * y * M / 16 / np.pi; Td = (90 / g / np.pi ** 2) ** .25 * np.sqrt(G * MP); o.append(dict(M=M, y=y, number=Y, dominate_below=Tdom, decay_temperature=Td, dominates=bool(Td < Tdom), thinning=max(1., Tdom / Td), bend_Hz=float(2.65e-8 * Td * (g / 106.75) ** (1 / 6)), life_s=6.582e-25 / G)); print({k: ("%.2g" % v if not isinstance(v, bool) else v) for k, v in o[-1].items()})
json.dump(o, open("../data/toe_pass13191_trace.json", "w"), indent=1)
