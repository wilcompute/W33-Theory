"""Pass 13168 D: number of families with measured strengths.  Light: standard model with n families and one Higgs; extras of the 27 (5+5bar per family) heavy at M.
First order.  Is there a scale below Planck where a force blows up?  And without a Higgs: which force ties first when all is massless?"""
import json
import numpy as np
MZ, MP = 91.19, 1.22e19; a0 = np.array([59.0, 29.6, 1 / .118])           # 1/alpha of light charge (5/3), weak, colour at MZ
sm = lambda n: np.array([4 / 3 * n + 1 / 10, -22 / 3 + 4 / 3 * n + 1 / 6, -11 + 4 / 3 * n]); ex = lambda n: 2 / 3 * n * np.array([1, 1, 1.])
rows = []
for n in range(1, 11):
    for M in (1e3, 1e10):
        b1, b2 = sm(n), sm(n) + ex(n); x = a0 - b1 / (2 * np.pi) * np.log(M / MZ); blow = []
        for i in range(3):
            t = np.inf
            if b1[i] > 0 and 2 * np.pi * a0[i] / b1[i] < np.log(M / MZ): t = np.log10(MZ) + 2 * np.pi * a0[i] / b1[i] / np.log(10)
            elif b2[i] > 0 and x[i] > 0: t = np.log10(M) + 2 * np.pi * x[i] / b2[i] / np.log(10)
            blow.append(float(min(t, 999)))
        rows.append(dict(families=n, extras_GeV=M, log10_GeV_where_it_blows_up=dict(light=blow[0], weak=blow[1], colour=blow[2]), healthy_to_Planck=min(blow) > np.log10(MP), weak_free_at_end=bool(b2[1] < 0), colour_free_at_end=bool(b2[2] < 0)))
json.dump(rows, open("../data/toe_pass13168_families.json", "w"), indent=1, default=float)
for M in (1e3, 1e10): print(M, "healthy to Planck:", [r["families"] for r in rows if r["extras_GeV"] == M and r["healthy_to_Planck"]], "weak free for ever:", [r["families"] for r in rows if r["extras_GeV"] == M and r["weak_free_at_end"]], [(r["families"], round(min(r["log10_GeV_where_it_blows_up"].values()), 1)) for r in rows if r["extras_GeV"] == M and 3 < r["families"] < 9])
