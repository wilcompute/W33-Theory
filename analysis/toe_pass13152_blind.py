"""Pass 13152d: where could the rule come from?  Nobody computes a slope here.  Two kinds of blind trial and error on a bumped round world:
  a PAIR changes its length by a random amount; the change is kept if S rises (S needs only the families around the pair),
  two PARTNERS trade size at random (one grows, one shrinks); kept if S falls.
S = sum l gap + 2 V; change of S found from the gaps before and after (both ends of a small step), so only local readings are used.
'turns' = tries of partners for each try of pairs.  Also: is rest a point where no single player can gain (own second derivatives)?
usage: blind.py N SEED AMP TURNS ROUNDS [judge: right|same|none]"""
import json
import sys

import numpy as np
from toe_pass13151_rule import World, sphere

if __name__ == "__main__":
    N, seed, amp, turns, rounds = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
    judge = sys.argv[6] if len(sys.argv) > 6 else "right"
    X, T = sphere(N, seed)
    w = World(T, N)
    i, j = w.E.T
    l0 = 2 * np.arcsin(np.linalg.norm(X[i] - X[j], axis=1) / 2)
    rng = np.random.default_rng(seed + 10)
    H = w.second(l0)
    D = np.zeros((w.m, w.m))
    P = np.zeros((w.m, N))
    P[range(w.m), i] = P[range(w.m), j] = l0 / 2
    sw = P[:, i] - P[:, j]
    out = dict(texts=N, seed=seed, amp=amp, turns=turns, judge=judge, pair_own=[float(np.diag(H).min()), float(np.diag(H).max())], trade_own=[float(q((sw * (H @ sw)).sum(0))) for q in (np.min, np.max)])
    fam = [np.where((w.id == e).any(1))[0] for e in range(w.m)]
    star = [np.where((w.T == v).any(1))[0] for v in range(N)]
    of = [np.where((w.E == v).any(1))[0] for v in range(N)]

    def local(ts, l):
        """sum of angles, per family pair, of these families"""
        c = np.cos(l[w.id[ts]])
        G = np.ones((len(ts), 4, 4))
        for k, (a, b) in enumerate(((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))):
            G[:, a, b] = G[:, b, a] = c[:, k]
        C = np.linalg.inv(G)
        d = np.sqrt(np.einsum("bii->bi", C))
        q = -C / d[:, :, None] / d[:, None]
        th = np.arccos(np.clip(np.stack([q[:, 2, 3], q[:, 1, 3], q[:, 1, 2], q[:, 0, 3], q[:, 0, 2], q[:, 0, 1]], 1), -1, 1))
        return th, np.linalg.det(G).min() > 0

    l = l0 * (1 + amp * rng.uniform(-1, 1, w.m))
    g = w.gap(l)
    assert np.isfinite(g).all()
    step = np.full(2, amp / 2)
    hist = [[0, float(np.sqrt((g**2).mean())), float((l * g).sum())]]

    def attempt(ts, es, dl, sign):
        global l, g
        a, _ = local(ts, l)
        n = l.copy()
        n[es] += dl
        b, ok = local(ts, n)
        if not ok:
            return False
        dg = np.zeros(w.m)
        np.add.at(dg, w.id[ts], a - b)
        dS = ((g[es] + dg[es] / 2) * dl).sum()  # dS = sum gap dl, middle of the step
        if sign and dS * sign <= 0:
            return False
        l = n
        g = g + dg
        return True

    s1, s2 = (1, -1) if judge == "right" else (-1, -1) if judge == "same" else (0, 0)
    lm = l0.mean()
    for r in range(1, rounds + 1):
        won = np.zeros(2)
        seq = rng.permutation(np.r_[np.zeros(w.m, int), np.ones(int(turns * w.m), int)])
        for kind in seq:
            e = rng.integers(w.m)
            if kind == 0:
                won[0] += attempt(fam[e], np.array([e]), np.array([step[0] * lm * rng.normal()]), s1)
            else:
                a, b = i[e], j[e]
                z = step[1] * rng.normal()
                ea, eb = of[a], of[b]
                es = np.concatenate([ea[ea != e], eb[eb != e]])
                dl = np.concatenate([l[ea[ea != e]] * z / 2, -l[eb[eb != e]] * z / 2])
                won[1] += attempt(np.union1d(star[a], star[b]), es, dl, s2)
        rate = won / np.maximum(1, [w.m, int(turns * w.m)])
        if judge != "none":
            step *= np.where(rate > 0.25, 1.2, 0.8)
        g = w.gap(l)
        if not np.isfinite(g).all():
            out["torn"] = r
            break
        if r % max(1, rounds // 12) == 0 or r == 1:
            hist.append([r, float(np.sqrt((g**2).mean())), float((l * g).sum())])
    out["history"] = hist
    out["gain"] = hist[0][1] / hist[-1][1]
    print({k: v for k, v in out.items() if k != "history"}, "\n", [[a, float("%.3g" % b)] for a, b, _ in hist], flush=True)
    json.dump(out, open(f"../data/toe_pass13152_blind_{N}_{seed}_{amp}_{turns}_{judge}.json", "w"), indent=1)
