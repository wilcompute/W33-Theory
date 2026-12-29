"""Pass 13130e: goals that keep moving.  Worlds of 13129d (each text carries its own care m; error E0 2^-m), task whose two roles are exchanged every PERIOD rounds, 72000 rounds.  Does the care settle, and does it depend on how fast the goal moves?
Periods 900, 3000, 12000, never; start careless (0) and careful (7).  Care and skill averaged over the last 24000 rounds; still worlds (no task) for comparison are in 13129."""
import json, sys, numpy as np
from multiprocessing import Pool
from toe_pass13126_lock import fresh, L
from toe_pass13129_rate import run, lv
side = 40; N = side * side; E0 = .04


def one(j):
    per, m0, s, blocks = j; r = np.random.default_rng(s); S, O, H, K = fresh(N); G = np.zeros(L, np.int64); G[:3] = 7, 2, 4; G[3:3 + m0] = 6; f = r.random(N) < .1; S[f] = G; O[f] = -1; lev = np.full(N, -1); h = []
    for b in range(blocks):
        sw = per > 0 and (b // per) % 2 == 1
        if per and b % per == 0: lev[:] = -1
        run(S, O, H, K, side, .003, .03, E0, 0., 300, 1000 * s + b, 2, sw, lev); live = (S == 7).any(1) & (S == 2).any(1) & (S == 4).any(1) & ((O == -1) | (H[:, 1] >= L)); m = (S[live] == 6).sum(1); l = np.array([lv(x, sw) for x in S[live]]); h.append([float(live.mean()), float(m.mean()) if live.any() else -1., float((l >= 3).mean()) if live.any() else 0., float((l == 5).mean()) if live.any() else 0.])
    return dict(period=300 * per, start=m0, seed=s, history=h)


if __name__ == "__main__":
    J = [(p, m, s, 240) for s in range(4) for p in (3, 10, 40, 0) for m in (0, 7)]
    with Pool(2) as P: R = P.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13130_moving.json", "w"))
    for p in (900, 3000, 12000, 0):
        for m in (0, 7): q = np.array([[np.mean(r["history"][a:a + 80], 0) for a in (0, 80, 160)] for r in R if (r["period"], r["start"]) == (p, m)]); print("period", p, "start", m, "care by thirds", np.round(q[:, :, 1], 1).tolist(), "level>=3", np.round(q[:, 2, 2], 2).tolist(), "top", np.round(q[:, 2, 3], 2).tolist(), "life", np.round(q[:, 2, 0], 2).tolist())
