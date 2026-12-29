"""Pass 13132b: can 'who could influence whom' be read off records alone?  Correlation is symmetric, so it cannot tell before from after.  Containment can: my past is part of yours.
Every event leaves marks, 'copies' many; every later event that can be reached holds each of them with chance keep.  Given ONLY the numbers of marks shared by two events, S(x,y) (and S(x,x), its own number).
 rule: x before y if y holds as much of x's marks as chance keep allows: S(x,y)/S(x,x) not below keep by more than two standard errors, and S(y,y)>S(x,x).  keep itself is estimated from the table (best held marks of the richest events).
Tested: share of pairs with right answer; dimension of space-time read from the recovered order (Myrheim-Meyer)."""
import json, numpy as np
from scipy.special import gamma
from scipy.optimize import brentq
from toe_pass13127_confirm import events


def dim(r): return float(brentq(lambda d: gamma(d + 1) * gamma(d / 2) / (2 * gamma(1.5 * d)) - r, .8, 8))


def one(d, N, keep, copies, s):
    r = np.random.default_rng([d, N, s, 1]); X = events(d, N, r); D = X[None] - X[:, None]; C = (D[..., 0] > 0) & (D[..., 0]**2 >= (D[..., 1:]**2).sum(-1)); P = C | np.eye(N, dtype=bool); S = np.zeros((N, N), np.float32)
    for _ in range(copies): M = (P & (r.random((N, N)) < keep)).astype(np.float32); S += M.T @ M
    n = np.maximum(S.diagonal(), 1e-9); q = S / n[:, None]; big = n[None] > n[:, None]; ok = n >= 3; rich = np.nonzero(n > np.quantile(n, .5))[0]; top = np.sort(np.where(big, q, 0)[rich], 1)[:, -20:]; k = float(np.median(top[(top > 0).all(1)])) if (top > 0).all(1).any() else float(np.median(top)); sd = np.sqrt(k * (1 - k) / n)[:, None]; G = big & ok[:, None] & (q > k - 2 * sd - 1e-6); use = ok[:, None] & ok[None]; np.fill_diagonal(use, False); hit = (G & C).sum(); f = lambda c: float(np.clip(2 * c.sum() / (N * (N - 1)), 1e-4, .999))
    return dict(d=d, N=N, keep=keep, copies=copies, seed=s, keep_estimated=k, right=float((G == C)[use].mean()), found=float(hit / C.sum()), false=float((G & ~C).sum() / max(G.sum(), 1)), backwards=float((G & C.T).sum() / max(G.sum(), 1)), dimension=dim(f(G)), dimension_true_order=dim(f(C)))


def theorem(N=300):
    X = events(4, N, np.random.default_rng(0)); D = X[None] - X[:, None]; C = ((D[..., 0] > 0) & (D[..., 0]**2 >= (D[..., 1:]**2).sum(-1))) | np.eye(N, dtype=bool); M = C.astype(np.float32); S = M.T @ M; return bool(((S == S.diagonal()[:, None]) == C).all())


if __name__ == "__main__":
    KC = ((1., 1), (.5, 1), (.5, 10), (.5, 100), (.2, 100), (.5, 1000)); out = dict(exact_without_loss=theorem(), rows=[one(d, 500, k, c, s) for d in (2, 3, 4) for k, c in KC for s in range(2)]); json.dump(out, open("data/toe_pass13132_order.json", "w"), indent=1); print(out["exact_without_loss"])
    for d in (2, 3, 4):
        for k, c in KC: q = [r for r in out["rows"] if (r["d"], r["keep"], r["copies"]) == (d, k, c)]; print(d, k, c, {n: round(float(np.mean([r[n] for r in q])), 3) for n in ("keep_estimated", "right", "found", "false", "backwards", "dimension", "dimension_true_order")})
