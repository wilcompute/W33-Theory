"""Pass 13178 A2: the grid of 13177 again, but exchange = walk of duration t ON the grid.  10x10 response of 1/2 log det(1 - e^(-t L/sqrt g)) to slow waves of the ten rates; compare with Einstein's table for growing t (many steps -> labels forgotten).
 1-e^(-x) = x e^(-x/2) prod_n (1 + x^2/(2 pi n)^2):  log det = sum over (imaginary) masses m = +-2 pi i n/t  of log det(L + m sqrt g)  - (t/2) Tr(L/sqrt g).     predicted strength 1/(1152 t), sign attractive for odds det^(-1/2)."""
import json, sys
import numpy as np
from scipy.special import polygamma
from toe_pass13177_history import D, einstein
from concurrent.futures import ProcessPoolExecutor
w = np.ones(10); gi = D.T @ D; s = np.sqrt(np.linalg.det(gi)); g = np.linalg.inv(gi / s); dv = np.array([np.sum(np.outer(d, d) * g) for d in D]) / 2
def resp(a):
    L, n, t, NM = a; p = 2 * np.pi * np.arange(L) / L; P = np.stack(np.meshgrid(p, p, p, p, indexing="ij"), -1).reshape(-1, 4); k = 2 * np.pi * np.array(n) / L; out = np.zeros((10, 10))
    for Q in np.array_split(P, 12):
        a_ = 2 * np.sin(Q @ D.T / 2); b_ = 2 * np.sin((Q + k) @ D.T / 2); A = (a_ * a_) @ w; B = (b_ * b_) @ w; ab = a_ * b_; ok = (A > 1e-9) & (B > 1e-9); inv = np.where(ok, 1 / np.where(ok, A * B, 1), 0); out += (ab * inv[:, None]).T @ ab; c0 = np.zeros(len(A)); c1 = np.zeros(len(A)); c2 = np.zeros(len(A))
        for j in range(1, NM + 1):                     # V V/(A+ms)(B+ms) with V = ab + m dv, sum over +-: twice the real part.  the constant left for m -> inf taken out
            m = 2j * np.pi * j / t; z = 1 / ((A + m * s) * (B + m * s)); c0 += 2 * z.real; c1 += 2 * (m * z).real; c2 += 2 * (m * m * z - 1 / s ** 2).real
        u = -(t * t / 2 / np.pi ** 2) * float(polygamma(1, NM + 1)); c0 += u / s ** 2; c1 -= u * (A + B) / s ** 3; c2 += u * (A * A + A * B + B * B) / s ** 4      # all further masses, leading order
        out += (ab * c0[:, None]).T @ ab + np.outer(ab.T @ c1, dv) + np.outer(dv, ab.T @ c1) + np.outer(dv, dv) * c2.sum()
    out = -out / 4 / L ** 4
    # -(t/2) Tr L/sqrt g, factor 1/2 in front: second order:  change(w_e) at the middle of a link times change(1/sqrt g) at its ends
    c = np.cos(D @ k / 2); T = t / 2 * np.outer(c, dv) / s ** 2; out += (T + T.T) / 2
    return out, k
def job(a):
    L, t, NM = a; P0 = resp((L, (0,) * 4, t, NM))[0]; X, Y = [], []
    for n in ((1, 0, 0, 0), (1, 1, 0, 0), (1, 1, -1, 0)): P1, k = resp((L, n, t, NM)); P2, _ = resp((L, tuple(2 * x for x in n), t, NM)); X.append(einstein(k, w).ravel()); Y.append(((4 * (P1 - P0) - (P2 - P0) / 4) / 3).ravel())
    X, Y = np.concatenate(X), np.concatenate(Y); a = X @ Y / (X @ X); return dict(L=L, t=t, masses=NM, coefficient=float(a), predicted=1 / 1152 / t, explained=float(1 - ((Y - a * X) ** 2).sum() / (Y ** 2).sum()))
if __name__ == "__main__":
    J = [(12, .01, 2), (12, 1., 8), (12, 2., 8), (16, 2., 8), (16, 2., 16), (16, 4., 12), (20, 4., 12)]
    with ProcessPoolExecutor(4) as ex: out = list(ex.map(job, J))
    [print(o) for o in out]; json.dump(out, open("../data/toe_pass13178_grid.json", "w"), indent=1)
