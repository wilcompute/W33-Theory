"""Pass 13153b: one judge instead of two.  Light goes round a pair and meets itself: brightness cos^2(gap/2), full when nothing is missing.  Two partners compare their light:
brightness cos^2((g_i - g_j)/2), g_i = sum over pairs of i of l/2 gap.  A pair changes its length blindly, two partners trade size blindly; the change stays if THEIR OWN light got brighter.
PHOTONS: 0 = brightness known exactly, else n photons are counted before and after.   usage: light.py N SEED AMP PHOTONS ROUNDS [both|pairs]"""
import json
import sys

import numpy as np
from toe_pass13151_rule import World, sphere

PR = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
if __name__ == "__main__":
    N, seed, amp, nph, rounds = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(float(sys.argv[4])), int(sys.argv[5])
    who = sys.argv[6] if len(sys.argv) > 6 else "both"
    X, T = sphere(N, seed)
    w = World(T, N)
    i, j = w.E.T
    l0 = 2 * np.arcsin(np.linalg.norm(X[i] - X[j], axis=1) / 2)
    rng = np.random.default_rng(seed + 20)
    fam = [np.where((w.id == e).any(1))[0] for e in range(w.m)]
    star = [np.where((w.T == v).any(1))[0] for v in range(N)]
    of = [np.where((w.E == v).any(1))[0] for v in range(N)]

    def angles(ts, l):
        c = np.cos(l[w.id[ts]])
        G = np.ones((len(ts), 4, 4))
        for k, (a, b) in enumerate(PR):
            G[:, a, b] = G[:, b, a] = c[:, k]
        if np.linalg.eigvalsh(G).min() <= 0:
            return None
        C = np.linalg.inv(G)
        d = np.sqrt(np.einsum("bii->bi", C))
        q = -C / d[:, :, None] / d[:, None]
        return np.arccos(np.clip(np.stack([q[:, 2, 3], q[:, 1, 3], q[:, 1, 2], q[:, 0, 3], q[:, 0, 2], q[:, 0, 1]], 1), -1, 1))

    l = l0 * (1 + amp * rng.uniform(-1, 1, w.m))
    g = w.gap(l)
    assert np.isfinite(g).all()
    dark = lambda a: np.sin(a / 2) ** 2  # missing light
    seen = (lambda p: p) if nph == 0 else (lambda p: rng.binomial(nph, min(1.0, p)))
    step, lm = np.full(2, amp / 2), l0.mean()
    hist = [[0, float(np.sqrt((g**2).mean()))]]
    for r in range(1, rounds + 1):
        won = np.zeros(2)
        for kind in rng.permutation(np.r_[np.zeros(w.m, int), np.ones(2 * w.m if who == "both" else 0, int)]):
            e = rng.integers(w.m)
            a, b = i[e], j[e]
            if kind == 0:
                ts, es, dl = fam[e], np.array([e]), np.array([step[0] * lm * rng.normal()])
            else:
                z = step[1] * rng.normal()
                ea, eb = of[a][of[a] != e], of[b][of[b] != e]
                ts, es, dl = np.union1d(star[a], star[b]), np.r_[ea, eb], np.r_[l[ea] * z / 2, -l[eb] * z / 2]
            n = l.copy()
            n[es] += dl
            o, q = angles(ts, l), angles(ts, n)
            if q is None or o is None:
                continue
            dg = np.zeros(w.m)
            np.add.at(dg, w.id[ts], o - q)
            read = (lambda l, g: g[e]) if kind == 0 else (lambda l, g: (l[of[a]] * g[of[a]]).sum() / 2 - (l[of[b]] * g[of[b]]).sum() / 2)
            if seen(dark(read(n, g + dg))) < seen(dark(read(l, g))):
                l, g = n, g + dg
                won[kind] += 1
        step *= np.where(won / np.array([w.m, 2 * w.m]) > 0.2, 1.2, 0.8)
        if nph:  # steps smaller than the light can see are useless
            step = np.maximum(step, 0.3 / np.sqrt(nph))
        g = w.gap(l)
        if not np.isfinite(g).all():
            break
        if r % max(1, rounds // 12) == 0 or r == 1:
            hist.append([r, float(np.sqrt((g**2).mean()))])
    out = dict(texts=N, seed=seed, amp=amp, photons=nph, who=who, start=hist[0][1], end=float(np.median([h[1] for h in hist[-3:]])), history=hist)
    print({k: v for k, v in out.items() if k != "history"}, [[a, float("%.3g" % b)] for a, b in hist], flush=True)
    json.dump(out, open(f"../data/toe_pass13153_light_{N}_{seed}_{amp}_{nph}_{who}.json", "w"), indent=1)
