"""Pass 13177 C: one rule for a whole history: odds = (number of trees of the whole grid, weighted)^(-c/2), c = number of plain fields.  Rates w_e(x) may vary from place to place.  Grid: every place has the ten pair directions of five places (A4, 4 dimensions).
 S = (c/2) log(weighted trees) = (c/2) log det.  Second order in small waves of the rates: P(k) = P(0) + k^2 part + ...   Is the k^2 part Einstein's  -(a) sqrt(g) R ?  w_e d d^T = sqrt(g) g^(ab).
 compare the 10x10 table of the k^2 part with the exact linear Einstein table; other grid for control: cubic directions + face diagonals with other base rates."""
import json, sys
from itertools import combinations
import numpy as np
def dirs(): e = np.vstack([np.eye(4, dtype=int), np.zeros(4, int)]); return np.array([e[i] - e[j] for i, j in combinations(range(5), 2)])
D = dirs()
def table(L, n, w):                                     # second-order response of 1/2 log det: -1/4 sum_p V V / (D D), wave vector 2 pi n / L
    p = 2 * np.pi * np.arange(L) / L; P = np.stack(np.meshgrid(p, p, p, p, indexing="ij"), -1).reshape(-1, 4); k = 2 * np.pi * np.array(n) / L; out = np.zeros((10, 10))
    for Q in np.array_split(P, 8):
        a = 2 * np.sin(Q @ D.T / 2); b = 2 * np.sin((Q + k) @ D.T / 2); A = (a * a) @ w; B = (b * b) @ w; ok = (A > 1e-9) & (B > 1e-9); v = a[ok] * b[ok] / np.sqrt(A[ok] * B[ok])[:, None]; out += v.T @ v
    return -out / 4 / L ** 4, k
def einstein(k, w):                                     # quadratic form of  -sqrt(g) R  in the ten u_e
    gi = np.einsum("e,ea,eb->ab", w, D, D); s = np.sqrt(np.linalg.det(gi)); g_inv = gi / s; g = np.linalg.inv(g_inv); T = np.zeros((10, 10)); H = []                  # sqrt(g) g^-1 = gi ; det(gi) = det(g) in 4 dimensions
    for e in range(10): d = np.outer(D[e], D[e]) / s; tr = np.sum(d * g); H.append(-d + tr * g_inv / 2)
    k2 = k @ g_inv @ k; kk = k
    def q(x, y): X, Y = g @ x @ g, g @ y @ g; hx, hy = np.sum(x * g), np.sum(y * g); a, b = x @ k, y @ k; return .25 * k2 * np.sum(x * Y) - .25 * k2 * hx * hy + .25 * (hx * (k @ b) + hy * (k @ a)) - .5 * a @ g @ b
    return s * np.array([[q(x, y) for y in H] for x in H])
def test(w, L, ns):
    w = np.array(w, float); P0 = table(L, (0, 0, 0, 0), w)[0]; X, Y = [], []; rows = []
    for n in ns:
        P1, k = table(L, n, w); P2, _ = table(L, tuple(2 * x for x in n), w); K = (4 * (P1 - P0) - (P2 - P0) / 4) / 3; E = einstein(k, w); X.append(E.ravel()); Y.append(K.ravel())
        xi = np.random.default_rng(0).normal(size=(5, 4)); gi = np.einsum("e,ea,eb->ab", w, D, D); s = np.sqrt(np.linalg.det(gi)); B = np.array([np.outer(d, d)[np.triu_indices(4)] for d in D]).T; g_inv = gi / s; fl = []
        for v in xi: up = g_inv @ k; h = np.outer(up, v) + np.outer(v, up); dens = s * (-h + .5 * np.sum(h * np.linalg.inv(g_inv)) * g_inv); u = np.linalg.solve(B, dens[np.triu_indices(4)]); fl.append(abs(u @ K @ u) / (np.abs(np.linalg.eigvalsh(K)).max() * (u @ u)))
        rows.append(float(np.mean(fl)))
    X, Y = np.concatenate(X), np.concatenate(Y); a = X @ Y / (X @ X); return dict(coefficient=float(a), explained=float(1 - ((Y - a * X) ** 2).sum() / (Y ** 2).sum()), correlation=float(a * np.sqrt((X @ X) / (Y @ Y))), coordinate_waves=float(np.mean(rows)))
if __name__ == "__main__":
    ns = [(1, 0, 0, 0), (1, 1, 0, 0), (1, -1, 0, 0), (1, 1, -1, 0), (1, 2, 0, -1)]; out = {}
    z = einstein(np.array([.1, .2, -.1, .05]), np.ones(10)); print("check: Einstein table has 4 silent directions + signs", np.round(np.linalg.eigvalsh(z) / abs(z).max(), 4))
    for nm, w in (("five places, equal", np.ones(10)), ("unequal", [1, .6, .7, 1.2, .9, .5, 1.1, .8, .7, 1])):
        for L in (12, 18): out[f"{nm} L{L}"] = test(w, L, ns); print(nm, L, out[f"{nm} L{L}"], flush=True)
    json.dump(out, open("../data/toe_pass13177_history.json", "w"), indent=1)
