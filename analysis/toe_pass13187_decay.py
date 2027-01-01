"""Pass 13187 B: decay of the heavy quarks.  coupling y (circle matter)(family)(height).  Q -> family quark + Higgs: rate y^2 M / (16 pi).  the same coupling with the height itself mixes D with the family d: mass^2 = M_D^2 + (y h)^2, h = 1.2e16.
 lower end of y: decay before light nuclei form (1 s), or before the heavy quarks dominate.  upper end: strengths must still meet (miss < .5).  then: how long do they live if only gravity breaks their number (operators of dimension 5, 6, 7 with M5)?"""
import json
import numpy as np
import toe_pass13186_shift as S
import toe_pass13182_unify as U
HB = 6.582e-25; MP = 2.435e18; M5 = 6.65e17; h = 1.2e16
def miss(N, l, y, M=1.04e17):
    w = S.world(N, 4 * (N + 2), 1, l); q, d = w["Q_GeV"], np.hypot(w["D_GeV"], y * h); B = U.B / 2 / np.pi; LM = np.log(M); v = U.A - B * (LM - np.log(U.MZ)) - N / 2 / np.pi * (np.array([2 / 15, 2, 4 / 3]) * (LM - np.log(q)) + np.array([4 / 15, 0, 2 / 3]) * (LM - np.log(d))); return float(np.ptp(v)), q, float(d)
if __name__ == "__main__":
    Y = np.r_[0, np.logspace(-6, -1, 51)]; Ls = np.linspace(.51, 3, 250); o = dict(windows={}, lives={}, yields={})
    for N in (2, 3, 4, 5):
        for y in Y:
            g = np.array([miss(N, l, y)[0] for l in Ls[::2]]); k = np.where(g < .5)[0]
            if len(k): o["windows"].setdefault(str(N), []).append([float(y), float(Ls[::2][k[0]]), float(Ls[::2][k[-1]]), len(k)])
    Mq = miss(4, 1., 0)[1]; o["Q_GeV"] = Mq; o["y_for_one_second"] = float(np.sqrt(16 * np.pi * HB / Mq))
    al = 1 / 33.; x = 20.; sv = np.pi * al ** 2 / Mq ** 2                   # annihilation into the strong force stops at T = M/20
    Yq = 3.79 * x / (106.75 ** .5 * 5.01 * MP * Mq * sv); Td = 4 / 3 * Mq * Yq
    o["yields"] = dict(number_per_entropy=float(Yq), dominate_below_GeV=float(Td), y_to_avoid=float(np.sqrt(16 * np.pi * Td ** 2 * (np.pi ** 2 * 106.75 / 90) ** .5 / MP / Mq)))
    for d in (5, 6, 7, 8): G = Mq ** (2 * d - 7) / M5 ** (2 * d - 8) / (8 * np.pi * (16 * np.pi ** 2) ** (d - 4)) * (1 if d > 4 else 0); o["lives"][str(d)] = float(HB / G)
    for k, v in o["windows"].items(): print(k, [[float("%.3g" % a) for a in x] for x in v[::5]], v[-1])
    print({k: v for k, v in o.items() if k != "windows"}); json.dump(o, open("../data/toe_pass13187_decay.json", "w"), indent=1)
