"""Pass 13155a: how much entanglement does one partnership carry across a border, and what does the sky then count?
Quiet gravity waves of a round world of N texts.  Region = all pairs with both ends in a ball.  What can be asked inside:  a.x with a.push = 0 (bends made of inner pairs) and the matching speeds.
Entropy of the region from its table of spreads.  Compared with the number of pairs cut by the border.   Gravity's strength does not enter (small waves).
usage: count.py N SEED   |  count.py sky"""
import glob
import json
import sys

import numpy as np

if sys.argv[1] != "sky":
    import toe_pass13155_whole as W
    from toe_pass13151_rule import sphere

    N, seed = int(sys.argv[1]), int(sys.argv[2])
    Y, T = sphere(N, seed)
    E, l, M, w, bad = W.spectrum(Y, T)
    g = -np.sin(l)
    C = W.inertia_matrix(Y, np.sort(T, 1)) * g[:, None] * g[None]
    n = (C @ M).T  # rows, n m = 1
    i, j = E.T
    D = np.zeros((len(E), 4 * N))  # pushes on the unit world, in angles
    for a, b in ((i, j), (j, i)):
        for z in range(4):
            D[range(len(E)), 4 * a + z] -= (Y[b, z] - np.cos(l) * Y[a, z]) / np.sin(l)
    t = 2 * np.tan(l / 2) / 2
    D = np.c_[D, np.zeros((len(E), N))]
    D[range(len(E)), 4 * N + i] += t
    D[range(len(E)), 4 * N + j] += t
    rng = np.random.default_rng(seed)
    rows = []
    err = abs(n @ D).max()
    for c in range(6):
        o = rng.normal(size=4)
        o /= np.linalg.norm(o)
        r = np.arccos(np.clip(Y @ o, -1, 1))
        for cut in (0.8, 1.0, 1.2, 1.4, np.pi / 2):
            ins = r < cut
            A = np.where(ins[i] & ins[j])[0]
            cross = int((ins[i] != ins[j]).sum())
            u, s, _ = np.linalg.svd(D[A], full_matrices=True)
            a = u[:, (s > 1e-7 * s[0]).sum() :]
            if a.shape[1] < 3:
                continue
            x, p = a.T @ M[A], a.T @ (C @ M)[A]
            xx, pp = (x / (2 * w)) @ x.T, (p * w / 2) @ p.T
            v = np.sqrt(np.maximum(np.linalg.eigvals(xx @ pp).real, 0))
            v = np.maximum(v, 0.5 + 1e-13)
            S = float(((v + 0.5) * np.log(v + 0.5) - (v - 0.5) * np.log(np.maximum(v - 0.5, 1e-300))).sum())
            rows.append([float(cut), int(ins.sum()), len(A), a.shape[1], cross, S, float(4 * np.pi * np.sin(cut) ** 2), float(v.min())])
    R = np.array(rows)
    per = R[:, 5] @ R[:, 4] / (R[:, 4] @ R[:, 4])
    fit = np.linalg.lstsq(np.c_[R[:, 4], R[:, 3]], R[:, 5], rcond=None)[0]
    c = [float(np.corrcoef(R[:, 5], R[:, z])[0, 1]) for z in (4, 3)]
    out = dict(texts=N, seed=seed, wrong=bad, push_error=float(err), per_cut_pair=float(per), scatter=float(np.std(R[:, 5] / R[:, 4])), fit_cut_inner=fit.tolist(), correlation_cut_inner=c, longest_pitch2=(w[:10] ** 2).tolist(), rows=rows)
    print({k: v for k, v in out.items() if k != "rows"})
    for q in (0.8, 1.2, np.pi / 2):
        z = R[abs(R[:, 0] - q) < 1e-9]
        if len(z):
            print(round(q, 2), "inner waves", z[:, 3].mean().round(1), "cut", z[:, 4].mean().round(1), "S", z[:, 5].mean().round(2), "per cut pair", (z[:, 5] / z[:, 4]).mean().round(3))
    json.dump(out, open(f"../data/toe_pass13155_count_{N}_{seed}.json", "w"), indent=1)
else:
    per = {}
    for f in sorted(glob.glob("../data/toe_pass13155_count_[0-9]*.json")):
        q = json.load(open(f))
        if q["texts"] != 120:  # tidy world is a special case
            per.setdefault(q["texts"], []).append(float(np.mean([r[5] / r[4] for r in q["rows"] if r[0] > 1.5])))  # half worlds only: small balls hold too few whole bends
    big = max(per)
    s0 = float(np.mean(per[big]))
    As, ns, dn = 2.1e-9, (("Planck", 0.9649, 0.0042), ("Planck + ACT + DESI", 0.9743, 0.0034)), 0
    gain = 2 / As
    out = dict(per_cut_pair={str(k): [float(np.mean(v)), float(np.std(v))] for k, v in per.items()}, used=s0, gain_units=gain, gain_partnerships=gain / s0)
    # order of meeting: empty places u of the horizon are filled when p of them meet: du/dn = - k u^p.  Steps left N:  gain ~ N^(-p/(p-1)),  1 - n_s = p / ((p - 1) N)
    out["order"] = [dict(data=a, need=1 - n, err=e, **{f"p{p}": [1 - p / ((p - 1) * N) for N in (50, 60)] for p in (2, 3, 4)}, single=1 - 1 / 55, sigma={f"p{p}": min(abs(1 - p / ((p - 1) * N) - n) / e for N in np.linspace(50, 60, 101)) for p in (2, 3, 4, 99)}) for a, n, e in ns]
    # check of the claim by letting places meet at random (well mixed, 2 or 3 at a time)
    for p in (2, 3):
        U0, u, n, tr = 10**7, 10.0**7, 0.0, []
        rng = np.random.default_rng(p)
        while u > 300:
            h = 0.02 * (u / U0) ** (1 - p)
            k = rng.poisson(u * (u / U0) ** (p - 1) * h)
            tr.append([n, u, k / h])
            u, n = u - k, n + h
        tr = np.array(tr)
        z = (tr[:, 0] > 30) & (tr[:, 1] > 1000)
        out[f"meeting_{p}"] = dict(power=float(np.polyfit(np.log(tr[z, 0]), np.log(tr[z, 2]), 1)[0]), expected=-p / (p - 1))
    print(json.dumps(out, indent=1))
    json.dump(out, open("../data/toe_pass13155_count_sky.json", "w"), indent=1)
