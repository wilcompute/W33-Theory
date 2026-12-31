"""Pass 13167 E: can the unseen weight of clusters be cold gas in small clouds?  Weight needed at each distance: toe_pass13166_clusters.json (84 CLASH points,
law of galaxies).  Clouds of column S (g/cm2).  They must (1) not hit each other in 10 billion years, (2) not be stopped by the hot gas,
(3) hold together at 10 K: column of a ball with speed of sound c and weight m is about c^4/(G^2 m) x 9/(4 pi)... (virial, R=G m/(5 c^2)),
(4) hide less than a tenth of the X-ray light behind them, (5) fit the world's ration of ordinary matter."""
import json
import numpy as np
r = json.load(open("../data/toe_pass13166_clusters.json"))["rows"]
G, KPC, SUN, K, MP, GYR = 6.674e-8, 3.0857e21, 1.989e33, 1.381e-16, 1.673e-24, 3.156e16
rows = []; Rr = np.array([q["kpc"] for q in r]); Mh = np.array([q["hidden_suns"] for q in r]); ratio = np.array([q["needed_over_seen"] for q in r]); o = np.argsort(Rr); Rr, Mh, ratio = Rr[o], Mh[o], ratio[o]
al = np.gradient(np.log(Mh), np.log(Rr)); cs2 = K * 10 / (2.3 * MP)
for R, M, a, q in zip(Rr, Mh, al, ratio):
    rho = a * M * SUN / (4 * np.pi * (R * KPC) ** 3); v = 1.0e8 * (1 if R < 50 else 1.4); hot = M / q * a * SUN / (4 * np.pi * (R * KPC) ** 3)
    hit = rho * v * np.sqrt(2) * 10 * GYR; drag = hot * v * 10 * GYR; col = a / max(a - 1, .3) * M * SUN / (np.pi * (R * KPC) ** 2) / 1.5; S = max(hit, drag, 10 * col)
    m = 25 * cs2**2 / (np.pi * G**2 * S)          # S = m/(pi R^2), R = G m/(5 cs2)
    rows.append(dict(kpc=R, hidden_density=rho, column_no_hits=hit, column_no_drag=drag, column_hides_tenth=10 * col, column_needed=S, heaviest_cloud_suns=m / SUN, cloud_radius_au=G * m / (5 * cs2) / 1.496e13, clouds_per_hit_fraction_seen=col / S))
# rest of hidden to seen: does the unseen follow the hot gas?
step = dict(hidden_over_seen_total=dict(zip(map(str, Rr), (ratio - 1).round(2).tolist())), change_14_to_200=float((ratio[Rr == 200] - 1)[0] / (ratio[0] - 1)))
# ration: ordinary matter .0493 of all, all matter .315, share of matter in clusters above 1e14 suns today about .1 (Tinker)
bud = dict(ordinary=.0493, seen_in_clusters=.1 * .315 * .15, with_hidden=.1 * .315 * .15 * float(np.median(ratio)), share_of_ration=.1 * .315 * .15 * float(np.median(ratio)) / .0493)
json.dump(dict(rows=rows, follows=step, ration=bud), open("../data/toe_pass13167_gas.json", "w"), indent=1)
for q in rows: print({k: float(f"{v:.3g}") for k, v in q.items()})
print(step, bud)
