"""Pass 13162a: gravity's one opposite sign.
In the smooth round world the darkness form on 'how much each place is stretched' is  -(Laplace) - 3 :  step l = 0,1,2,.. of the round world has value (l+1)^2 - 4 = -3, 0, 5, 12, 21, with 1, 4, 9, 16, 25 directions.
Here: the same form on random worlds, the shape of the odd direction, and the signs of ALL length changes (stretch, waves, free moves).   usage: shape.py N SEED"""
import json
import sys

import numpy as np
from toe_pass13151_rule import sphere
from toe_pass13160_balance import rules
from toe_pass13161_decode import electric

N, seed = int(sys.argv[1]), int(sys.argv[2])
Y, T = sphere(N, seed)
T = np.sort(T, 1)
D = np.arccos(np.clip(Y @ Y.T, -1, 1))
np.fill_diagonal(D, 0.0)
E, l, H, _ = rules(Y, T)
H = (H + H.T) / 2
a, b = E.T
C = np.zeros((N, len(E)))
C[a, np.arange(len(E))] = C[b, np.arange(len(E))] = np.tan(l / 2)
R = 2 * C @ H @ C.T
R = (R + R.T) / 2
K = electric(T, 2 * np.sin(D / 2))
M = np.zeros(N)  # share of space of each text
for q in T:
    M[q] += abs(np.linalg.det(Y[q])) / 24
M *= 2 * np.pi**2 / M.sum()
s = 1 / np.sqrt(M)
ge, gv = np.linalg.eigh(R * s[:, None] * s)
ee, ev = np.linalg.eigh(K * s[:, None] * s)
print("H", H.shape, "gravity", ge[:3], ge[-3:], "electric", ee[:6])
odd = gv[:, np.argmin(ge)]
one = np.sqrt(M / M.sum())
# signs of all length changes: h = (stretch) + (rest at right angles for the form)
S = C.T  # columns = lengths changed by stretching one text
ew = np.linalg.eigvalsh(H)
t = 1e-9 * abs(ew).max()
u, w = np.linalg.eigh(R)
good = abs(u) > 1e-9 * abs(u).max()
P = S @ w[:, good] @ np.diag(1 / (2 * u[good] / 4)) @ w[:, good].T @ S.T  # not used for signs, kept as check
out = dict(N=N, seed=seed, overlap_with_whole_size=float(abs(odd @ one)), all_signs=[int((ew > t).sum()), int((ew < -t).sum()), int((abs(ew) <= t).sum())], stretch_signs=[int((u > 1e-9 * u.max()).sum()), int((u < -1e-9 * u.max()).sum())], lengths=len(E))
r, x = (np.sort(z) for z in (ge, ee))
norm = -3 / r[0]
out["scale"] = float(norm)
i = 0
for L in range(5):
    k = (L + 1) ** 2
    out[f"step{L}"] = dict(directions=k, gravity=float(np.mean(r[i : i + k])), spread=float(np.std(r[i : i + k])), electric=float(np.mean(x[i : i + k])))
    i += k
print(json.dumps(out, indent=1))
json.dump(out, open(f"../data/toe_pass13162_shape_{N}_{seed}.json", "w"))
