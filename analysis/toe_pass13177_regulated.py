"""Pass 13177 C2: does the program of C recognise Einstein when it must?  Plain field with cut-off that respects coordinates: 1/2[log det(L) - 2 log det(L+m) + log det(L+2m)], m = M^2 sqrt(g).
 known result: S = -(ln2 M^2 / (96 pi^2)) integral sqrt(g) R for M small against the grid: coefficient and the whole 10x10 table are predicted, nothing to fit."""
import json
import numpy as np
from toe_pass13177_history import D, einstein
def table(L, n, w, M2):
    gi = np.einsum("e,ea,eb->ab", w, D, D); s = np.sqrt(np.linalg.det(gi)); g = np.linalg.inv(gi / s); tr = np.array([np.sum(np.outer(d, d) * g) for d in D]) / s; dv = s * tr / 2                      # change of sqrt(g): half the trace of h, h = trace(change)/s
    p = 2 * np.pi * np.arange(L) / L; P = np.stack(np.meshgrid(p, p, p, p, indexing="ij"), -1).reshape(-1, 4); k = 2 * np.pi * np.array(n) / L; out = np.zeros((10, 10))
    for Q in np.array_split(P, 16):
        a = 2 * np.sin(Q @ D.T / 2); b = 2 * np.sin((Q + k) @ D.T / 2); A = (a * a) @ w; B = (b * b) @ w
        for c, m in ((1, 0.), (-2, M2), (1, 2 * M2)): ok = (A + m > 1e-9) & (B + m > 1e-9); v = (a[ok] * b[ok] + m * dv) / np.sqrt((A[ok] + m * s) * (B[ok] + m * s))[:, None]; out += c * v.T @ v
    return -out / 4 / L ** 4, k
if __name__ == "__main__":
    w = np.ones(10); out = []; gi = D.T @ D; s = np.sqrt(np.linalg.det(gi)); print("sqrt g", s)
    for L, M2 in ((16, .3), (16, .15), (22, .15)):
        P0 = table(L, (0,) * 4, w, M2)[0]; X, Y = [], []
        for n in ((1, 0, 0, 0), (1, 1, 0, 0), (1, 1, -1, 0)):
            P1, k = table(L, n, w, M2); P2, _ = table(L, tuple(2 * x for x in n), w, M2); X.append(einstein(k, w).ravel()); Y.append(((4 * (P1 - P0) - (P2 - P0) / 4) / 3).ravel())
        X, Y = np.concatenate(X), np.concatenate(Y); a = X @ Y / (X @ X); o = dict(L=L, M2=M2, coefficient=float(a), predicted=float(np.log(2) * M2 / 96 / np.pi ** 2), explained=float(1 - ((Y - a * X) ** 2).sum() / (Y ** 2).sum())); out.append(o); print(o, flush=True)
    json.dump(out, open("../data/toe_pass13177_regulated.json", "w"), indent=1)
