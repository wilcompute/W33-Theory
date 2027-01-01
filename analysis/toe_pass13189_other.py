"""Pass 13189 F: (1) which symmetry contains E6 with matter 27 and the cubic cost at ratio one?  grades of parents: bracket of two 27 gives a 27bar only with three labels (E8).  E_n chain: level 1, 2, 3 = 27 x n-5 labels, 27bar x pairs, 78 x triples.  counting rule for each.  supersymmetric resting value of the ratio: (104 + 2 b)/30, b = -36 + 3 n27 + 12 n78.
 (2) even event pattern (other track): count spread V^(1/2) for chance, V^(3/8) for the even one.  constant energy conjugate to four-volume: spread of energy = 1/spread of count.  compare with seen dark energy; and unevenness at the start."""
import json
from math import comb
import numpy as np
o = dict(chain={}, rest={}, even={})
for n in range(7, 12): k = n - 5; N = k + comb(k, 2); a = 4 * (1 + comb(k, 3)); o["chain"]["E%d" % n] = dict(labels=k, sets27=k, sets27bar=comb(k, 2), sets78=1 + comb(k, 3), cubic=bool(k >= 3), rule="%d > %d" % (a - 3, 4 * N - 2), works=a - 3 > 4 * N - 2)
for n27, n78 in ((0, 0), (1, 0), (3, 0), (0, 1), (4, 0), (4, 5)): b = -36 + 3 * n27 + 12 * n78; o["rest"]["%d,%d" % (n27, n78)] = (104 + 2 * b) / 30
V = (1 / 1.19e-61) ** 4; seen = 1.15e-123
for name, g in (("chance", .5), ("even", .375)): o["even"][name] = dict(spread=V ** g, energy_over_seen=V ** -g / seen, start={"%.0e" % H: (2.435e18 / H) ** (4 * (g - 1)) for H in (1e13, 3e14, 1e17)})
o["even"]["share_kept_to_match_seen"] = None; o["even"]["needed_evenness_for_ripples"] = 4.6e-5; print(json.dumps(o)); json.dump(o, open("../data/toe_pass13189_other.json", "w"), indent=1)
