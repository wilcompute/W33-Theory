"""Pass 13123e: a loss rate that evolves.  Sheet of places, blank or a living copier with armour k=0..12: death rate w e^{-k/4}, copying probability e^{-(k/12)^2 * 1.5}: protection costs speed.
 1) Where does evolution settle, and which k gives the largest margin to extinction (highest critical w for a uniform population)?
 2) w rises slowly: does a population that can evolve survive where every fixed founder dies?"""
import json, numpy as np
from numba import njit
from multiprocessing import Pool


@njit(cache=True)
def live(m, k0, mut, w0, w1, T, seed, mixed):
    np.random.seed(seed); N = m * m; S = np.full(N, -1, np.int64); out = np.zeros((T // 50, 4))
    for i in range(N):
        if np.random.random() < .5: S[i] = k0
    for t in range(T):
        w = w0 + (w1 - w0) * t / T
        for _ in range(N):
            i = np.random.randint(N); k = S[i]
            if k < 0: continue
            if np.random.random() < w * np.exp(-k / 4): S[i] = -1; continue
            if np.random.random() < np.exp(-1.5 * (k / 12)**2):
                if mixed: j = np.random.randint(N)
                else: x, y = i // m, i % m; q = np.random.randint(4); x = (x + (q == 0) - (q == 1)) % m; y = (y + (q == 2) - (q == 3)) % m; j = x * m + y
                if S[j] < 0:
                    if np.random.random() < mut: k = min(12, max(0, k + (1 if np.random.random() < .5 else -1)))
                    S[j] = k
        if t % 50 == 49:
            n = 0; a = 0
            for i in range(N):
                if S[i] >= 0: n += 1; a += S[i]
            out[t // 50] = np.array([float(t + 1), w, n / N, a / max(n, 1)])
    return out


def one(j):
    name, k, mut, w0, w1, T, s, x = j; h = live(96, k, mut, w0, w1, T, s, x); a = h[h[:, 2] > .01]
    return dict(kind=name, armour=k, seed=s, mixed=x, last_loss_alive=float(a[-1, 1]) if len(a) else 0., final_armour=float(h[-10:, 3].mean()), final_density=float(h[-10:, 2].mean()), history=h[::2].tolist())


if __name__ == "__main__":
    J = [("settle", k, .02, .2, .2, 6000, s, x) for k in (0, 12) for x in (False, True) for s in (1, 2)] + [("ramp fixed", k, 0., .1, 6., 4000, 1, False) for k in range(13)] + [("ramp evolving", 0, .02, .1, 6., 4000, s, False) for s in (1, 2, 3, 4)] + [("fixed density", k, 0., .2, .2, 1000, 1, False) for k in range(13)]
    with Pool(3) as P: R = P.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13123_armour.json", "w"), indent=1); g = lambda n: [r for r in R if r["kind"] == n]
    print("settle", [(r["armour"], r["mixed"], round(r["final_armour"], 2), round(r["final_density"], 3)) for r in g("settle")]); print("ratio copy/loss best at k =", int(np.argmax([np.exp(k / 4 - 1.5 * (k / 12)**2) for k in range(13)])))
    print("loss at which it dies, fixed", [round(r["last_loss_alive"], 2) for r in g("ramp fixed")]); print("evolving from k=0", [(round(r["last_loss_alive"], 2), round(r["final_armour"], 1)) for r in g("ramp evolving")]); print("density", [round(r["final_density"], 3) for r in g("fixed density")])
