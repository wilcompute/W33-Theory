"""Pass 13188 C: a top at low energy.  a direction of size 2 pi/E that only gravity feels: energy of its top, and the gravity scale it implies.  then a second growth at rate H2: it must give the missing powers of e, but its own start ripples must be small at the lengths we see."""
import json
import numpy as np
import toe_pass13187_second as S
MP = S.MP; e = S.C["eta"]; s = float(S.s(e)); H1 = S.largest(e); V1 = (3 * (H1 * MP) ** 2) ** .25; full = json.load(open("../data/toe_pass13184_tension.json"))["12,8"]["C"]; from_top = V1 / S.C["scale_GeV"]
g = 5 * 1.03693 * 1.32934 / np.pi ** 2.5 / (2 * np.pi) ** 4                # gravity alone: 5 states
o = dict(rate_first=H1, energy_first=V1, size_if_same_content_GeV=3.12e17 * from_top, size_if_gravity_only_GeV=float(3.12e17 * from_top * (full / g) ** .25)); E = o["size_if_gravity_only_GeV"]; o["M5_from_that_size"] = float((MP ** 2 * E / 2 / np.pi) ** (1 / 3)); o["our_M5"] = 6.65e17; o["both_sizes_M6"] = float((MP ** 2 * E * 3.12e17 / 4 / np.pi ** 2) ** .25)
need = lambda H: 61 + .5 * np.log(H1 / 1e14) * .5 + .5 * np.log(H / 1e14) * .5 - 8 - S.window(e, H1); o["second_growth"] = {}
for H in (1e6, 1e3, 1., 1e-3, 1e-6, 1e-9, 1e-12):
    out = {"%g" % p: float(np.log(2 * np.pi * MP * s * p / H) / s) for p in (1., 1e-2, 1e-4)}; T = (90 / np.pi ** 2 / 106.75) ** .25 * (H * MP) ** .5; o["second_growth"]["%.0e" % H] = dict(powers_for_start_ripple=out, needed=float(need(H)), hottest_after_GeV=float(T))
ok = lambda p: next((H for H in 10. ** np.arange(8, -20, -.05) if np.log(2 * np.pi * MP * s * p / H) / s >= need(H)), None); o["largest_second_rate"] = {"%g" % p: float(ok(p)) for p in (1., 1e-2, 1e-4)}; o["hottest"] = {k: float((90 / np.pi ** 2 / 106.75) ** .25 * (v * MP) ** .5) for k, v in o["largest_second_rate"].items()}; print(json.dumps(o)); json.dump(o, open("../data/toe_pass13188_low.json", "w"), indent=1)
