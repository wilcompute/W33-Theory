"""Pass 13005, part 2b.  Four continuous neutrino settings (two ratios, two phases) against four numbers: for each target delta the lowest chi2 of the four numbers, quark points of the best fits.  Many random starts.   usage: script.py label seed"""
import math, sys, json, itertools
lab, seed = sys.argv[1], int(sys.argv[2]); sys.argv = ["x", lab, "400"]
import os; src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "toe_pass13005_nuphase.py"), encoding="utf-8").read().split("for s in itertools.product")[0]; exec(src)
rg = np.random.default_rng(seed); out = {}
Us = []
for s in itertools.product((1, -1), (1, -1), (1,)):
    c = Lp.sizes(W, np.array(s))
    if c is not None: e, U0 = np.linalg.eigh((W * c) @ W.conj().T); Us.append((s, U0[:, np.argsort(-abs(e))]))
n = lambda p: np.array([1, np.exp(p[0] + 1j * p[2]), np.exp(p[1] + 1j * p[3])])
for tg in range(0, 360, 30):
    best = (1e9,)
    for s, Ue in Us:
        def f(p):
            if np.max(np.abs(p[:2])) > 9: return np.full(5, 1e3)
            o, d, *_ = obs(Ue, n(p)); r = np.r_[(o - T) / E, ((d - tg + 180) % 360 - 180) / 3.]; return r if np.all(np.isfinite(r)) else np.full(5, 1e3)
        for _ in range(45):
            q = least_squares(f, np.r_[rg.uniform(-3, 3), rg.uniform(-3, 4), rg.uniform(0, 2 * np.pi, 2)], max_nfev=40); r = f(q.x); c2 = float(np.sum(r[:4] ** 2))
            if abs(r[4]) < 5 and c2 < best[0]: o, d, su, mb = obs(Ue, n(q.x)); best = (c2, d, su, mb, s, np.degrees(q.x[2:]).round(0).tolist())
    out[tg] = [float(v) if not isinstance(v, (tuple, list)) else list(v) for v in best]
print(lab, {t: (round(v[0], 1), round(v[1]) if len(v) > 1 else None, round(v[2], 1) if len(v) > 2 else None) for t, v in out.items()}); json.dump(out, open(os.path.join(ROOT, "data", f"toe_pass13005_pull_{lab}.json"), "w"), indent=1)
