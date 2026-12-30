"""Pass 13155e: shared light in a world WITH matter.  Rule: every text with matter holds its share of bend (sum over its pairs of l gap / 2 = - mass, a fixed number, a charge);
within that the light around all pairs should be as bright as possible: least  sum_e w_e gap_e^2.  Is that Einstein's rest?
Why it can be: in smooth space the bend is a table G (six numbers) that is conserved, k.G = 0, and matter fixes its trace.  The conserved table with fixed trace and least sum of squares is
G ~ (1 - k k / k^2) mass, and that is exactly the bend around matter at rest in Einstein's theory.  The price of holding the bend (the multiplier) is then the clock rate.
Flat random floor, small masses:  gap = - H x (sign fixed below), Einstein at rest: gap = H P phi with P' gap = mass.
Weights w_e: 'one' = 1; 'shared' = number of families around the pair; 'smooth' = l / area dual to the pair, so that the sum is the smooth integral.
usage: matter.py N SEED"""
import json
import sys

import numpy as np

from toe_pass13152_time import dense, floor, share

N, seed = int(sys.argv[1]), int(sys.argv[2])
X, s, en, V, l, ids, h = floor(N, seed)
m = len(l)
H = dense(h, ids, m)
P, _ = share(en, l, N)
W = P.T @ H @ P
rng = np.random.default_rng(seed)
one = np.ones(N) / np.sqrt(N)
e, v = np.linalg.eigh(H)
R = v[:, abs(e) > 1e-8]  # gaps that a list can have at all (conserved: pushes taken out)
out = dict(texts=N, seed=seed, pairs=m, possible_gaps=R.shape[1])
fam = np.bincount(ids.ravel(), minlength=m).astype(float)
vv = V[ids]
vol = abs(np.linalg.det(vv[:, :3])) / 6
share_v = np.zeros(m)
np.add.at(share_v, ids.ravel(), np.repeat(vol / 6, 6))  # volume that belongs to a pair; dual area = 3 vol / l
weights = dict(one=np.ones(m), shared=fam, smooth=l**2 / share_v)
mid_i = X * s
# long waves of the bend table: G_ij(k) = sum_e l gap v_i v_j / l^2 exp(i k x), split into the shared part (1 - kk) / 2 x trace and the two gravity-wave shapes
mid = mid_i[en[:, 0]] + V / 2


def table(q, nmax=2):
    r = []
    for n in np.ndindex(5, 5, 5):
        n = np.array(n) - 2
        if 0 < n @ n <= nmax and tuple(n) > (0, 0, 0):
            z = np.einsum("e,ei,ej->ij", q / l * np.exp(2j * np.pi * mid @ n / s), V, V)
            a = np.linalg.svd(n[None].astype(float))[2][1:]
            r.append([a[0] @ z @ a[0] + a[1] @ z @ a[1], a[0] @ z @ a[0] - a[1] @ z @ a[1], 2 * a[0] @ z @ a[1]])
    r = np.array(r)
    return r[:, 0], r[:, 1:]


rows = []
for name in ("smooth lump and hole", "single text and hole", "random masses"):
    if name[1] == "m":
        d = lambda c: ((mid_i - c - np.round((mid_i - c) / s) * s) ** 2).sum(1)
        M = np.exp(-d(np.zeros(3)) / (2 * (s / 6) ** 2)) - np.exp(-d(np.full(3, s / 2)) / (2 * (s / 6) ** 2))
    elif name[0] == "s":
        M = np.zeros(N)
        M[0], M[int(np.argmax(((mid_i - mid_i[0] - np.round((mid_i - mid_i[0]) / s) * s) ** 2).sum(1)))] = 1, -1
    else:
        M = rng.normal(size=N)
    M = M - M.mean()
    phi = np.linalg.lstsq(W, M, rcond=1e-10)[0]
    phi -= phi.mean()
    ein = H @ (P @ phi)
    assert np.linalg.norm(P.T @ ein - M) < 1e-6 * np.linalg.norm(M)
    row = dict(matter=name)
    for wn, w in weights.items():
        # least q' w q, q = R c, P' R c = M
        A = R.T @ (w[:, None] * R)
        B = P.T @ R
        Ai = np.linalg.inv(A)
        S = B @ Ai @ B.T
        lam = np.linalg.lstsq(S, M, rcond=1e-10)[0]
        q = R @ (Ai @ (B.T @ lam))
        lam -= lam.mean()
        c = lambda a, b: float(a @ b / np.linalg.norm(a) / np.linalg.norm(b))
        free = np.linalg.lstsq(B, M, rcond=1e-10)[0]
        rand = R @ (free + (lambda z: z - np.linalg.lstsq(B, B @ z, rcond=1e-10)[0])(rng.normal(size=R.shape[1])) * np.linalg.norm(free) / np.sqrt(R.shape[1]))
        row[wn] = dict(gap_match=c(q, ein), brightness_excess_of_Einstein=float((ein * w) @ ein / ((q * w) @ q) - 1), clock_match=abs(c(lam, phi)), clock_ratio=float(lam @ phi / (phi @ phi)), excess_of_random=float((rand * w) @ rand / ((q * w) @ q) - 1), random_match=c(rand, ein))
        if wn == "smooth":
            (a, b), (a1, b1) = table(ein), table(q)
            row["long_waves"] = dict(Einstein_wave_shapes=float(np.linalg.norm(b) / np.linalg.norm(a)), light_wave_shapes=float(np.linalg.norm(b1) / np.linalg.norm(a1)), trace_ratio=float((a1 @ a.conj()).real / (abs(a) ** 2).sum()), random_wave_shapes=float((lambda z: np.linalg.norm(z[1]) / np.linalg.norm(z[0]))(table(rand))))
            if N <= 150 and name[1] == "m":  # blind trials: one pair at a time changes, the change stays if the light near it (and the bend held by its two texts) likes it better
                mu = 30.0
                near = [np.nonzero(abs(H[f]) > 1e-14)[0] for f in range(m)]
                hv = [H[f, near[f]] for f in range(m)]
                Pn = [np.unique(en[near[f]]) for f in range(m)]
                PH = P.T @ H
                gap, held, st, hist = np.zeros(m), -M.copy(), np.full(m, 0.3 * np.abs(M).max()), []
                for r in range(1501):
                    for f in rng.integers(m, size=m):
                        dx = st[f] * rng.normal()
                        i, t = near[f], Pn[f]
                        g1, h1 = gap[i] + dx * hv[f], held[t] + dx * PH[t, f]
                        if (w[i] * (g1**2 - gap[i] ** 2)).sum() + mu * (h1**2 - held[t] ** 2).sum() < 0:
                            gap[i], held[t] = g1, h1
                            st[f] *= 1.3
                        else:
                            st[f] *= 0.85
                    if r % 150 == 0:
                        hist.append([r, c(gap, ein), c(gap, q), float(np.linalg.norm(held) / np.linalg.norm(M))])
                row["blind"] = hist
                print("blind", [[round(z, 4) for z in a] for a in hist], flush=True)
    rows.append(row)
    print(name, {k: {a: round(b, 4) for a, b in v.items()} for k, v in row.items() if isinstance(v, dict)}, flush=True)
out["rows"] = rows
json.dump(out, open(f"../data/toe_pass13155_matter_{N}_{seed}.json", "w"), indent=1)
