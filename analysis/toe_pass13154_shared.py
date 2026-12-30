"""Pass 13154d: light that lives in the space itself, and no trades.
ring(): polarised light is carried from family to family around a pair, half to the left, half to the right (frame of every family, turned across the common triangle by the true lengths).
The two halves meet with brightness cos^2(gap/2) for every polarisation across the pair: the brightness formula of 13153 is what light does.
main: a pair changes its length blindly and the change stays if the light around ALL pairs of the touching families gets brighter together (shared light), no trade of sizes.
usage: shared.py N SEED AMP PHOTONS ROUNDS"""
import json
import sys

import numpy as np
from toe_pass13151_rule import World, sphere

PR = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
def carry(ls):
    """ls: for every family around the pair (order a, b, c_k, c_k+1) the 4 x 4 table of lengths.  Light at the pair, polarisation across it, carried through all families: turn = sum of angles.
    Done with frames: in family k the plane across the pair has unit vectors towards c_k and c_k+1."""
    R = np.eye(2)
    for L in ls:
        p = np.linalg.cholesky(np.cos(L))  # rows = points a b c d in R^4
        u = np.linalg.qr(p[:2].T, mode="complete")[0][:, 2:]  # plane across the pair (two directions)
        c, d = p[2] @ u, p[3] @ u
        c, d = c / np.linalg.norm(c), d / np.linalg.norm(d)
        turn = np.array([[c @ d, -(c[0] * d[1] - c[1] * d[0])], [c[0] * d[1] - c[1] * d[0], c @ d]])
        turn = turn if turn[1, 0] >= 0 else turn.T  # same sense of going round
        R = turn @ R
    return R


def polarised(w, l, e):
    """half of the light goes round the pair in one step sense and meets the half that stayed: amplitude (1 + R)/2"""
    a, b = w.E[e]
    fam = [w.T[t] for t in np.where((w.id == e).any(1))[0]]
    at = {}
    for k, (p, q) in enumerate(w.E.tolist()):
        at[p, q] = at[q, p] = l[k]
    rest = [[int(v) for v in f if v not in (a, b)] for f in fam]
    order = [rest.pop(0)]
    while rest:
        k = next(i for i, r in enumerate(rest) if order[-1][1] in r)
        r = rest.pop(k)
        order.append(r if r[0] == order[-1][1] else r[::-1])
    ls = []
    for c, d in order:
        v = [int(a), int(b), c, d]
        ls.append(np.array([[0 if p == q else at[p, q] for q in v] for p in v]))
    R = carry(ls)
    return [float(np.linalg.norm((v + R @ v) / 2) ** 2) for v in np.eye(2)]


if __name__ == "__main__":
    N, seed, amp, nph, rounds = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(float(sys.argv[4])), int(sys.argv[5])
    who = "shared"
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
    test = [[*polarised(w, l, e), float(np.cos(g[e] / 2) ** 2)] for e in range(0, w.m, 7)]
    print("polarised light against cos^2(gap/2): largest difference", max(abs(np.array(t[:2]) - t[2]).max() for t in test), "least brightness", min(t[2] for t in test))
    dark = lambda a: np.sin(a / 2) ** 2  # missing light
    seen = (lambda p: p) if nph == 0 else (lambda p: rng.binomial(nph, min(1.0, p)))
    step, lm = np.full(2, amp / 2), l0.mean()
    hist = [[0, float(np.sqrt((g**2).mean()))]]
    for r in range(1, rounds + 1):
        won = np.zeros(2)
        for kind in rng.permutation(np.r_[np.zeros(w.m, int), np.zeros(0, int)]):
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
            near = np.unique(w.id[ts])  # pairs of all families that touch this pair
            before, after = dark(g[near]).mean(), dark((g + dg)[near]).mean()
            if seen(after) < seen(before):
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
    out = dict(polarised=float(max(abs(np.array(t[:2]) - t[2]).max() for t in test)), texts=N, seed=seed, amp=amp, photons=nph, who=who, start=hist[0][1], end=float(np.median([h[1] for h in hist[-3:]])), history=hist)
    print({k: v for k, v in out.items() if k != "history"}, [[a, float("%.3g" % b)] for a, b in hist], flush=True)
    json.dump(out, open(f"../data/toe_pass13154_shared_{N}_{seed}_{amp}_{nph}_{who}.json", "w"), indent=1)
