"""Pass 13136b: spin turns in 3+1 from counts.  Event x and four later events y1<y2<y3<y4: ten counts, own time ~ N^(1/4).
The ten own times give all angles cosh(eta_ij); from them the four directions of motion, up to turning everything and one mirror.
Loops 1-2-3-1 and 1-3-4-1 now turn a spin about DIFFERENT axes (SL(2,C) matrices).  Read: half-turn of each loop, of one after
the other, and of the commutator (does the order of the loops matter?).  Against truth, for smallest count n."""
import json

import numpy as np

SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def boost(a, b):
    up = lambda v, s: v[0] * np.eye(2) + s * np.tensordot(v[1:], SIG, 1)
    return (np.eye(2) + up(b, 1) @ up(a, -1)) / np.sqrt(2 * (1 + a[0] * b[0] - a[1:] @ b[1:]))


def angles(p):
    L = lambda *w: np.linalg.multi_dot([boost(p[i], p[j]) for i, j in zip(w[:-1], w[1:])][::-1])
    A, B = L(0, 1, 2, 0), L(0, 2, 3, 0)
    t = lambda M: float(np.arccos(np.clip(np.trace(M).real / 2, -1, 1)))
    return [t(A), t(B), t(B @ A), t(A @ B @ np.linalg.inv(A) @ np.linalg.inv(B))]


def from_gram(g):
    w, V = np.linalg.eigh(g)
    if w[-1] <= 0:
        return None
    x = np.sqrt(np.maximum(-w[:3], 0))[:, None] * V[:, :3].T
    t = np.sqrt(w[-1]) * V[:, 3]
    p = np.vstack([t * np.sign(t.sum()), x]).T
    n = p[:, 0] ** 2 - (p[:, 1:] ** 2).sum(1)
    return p / np.sqrt(n)[:, None] if (n > 0).all() and (p[:, 0] > 0).all() else None


def point_set(rap):
    u = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / 3**0.5
    p = np.column_stack([np.full(4, np.cosh(rap)), np.sinh(rap) * u])
    return p


def study(rap, n, trials, seed):
    r = np.random.default_rng(seed)
    p = point_set(rap)
    dot = lambda a, b: a[0] * b[0] - a[1:] @ b[1:]
    ch = dot(p[0], p[1])
    f = 1.15 * (ch + np.sqrt(ch * ch - 1))
    Y = np.vstack([np.zeros(4), p * (f ** np.arange(4))[:, None]])
    s = np.array([[dot(Y[j] - Y[i], Y[j] - Y[i]) if j > i else 0 for j in range(5)] for i in range(5)])
    iu = np.triu_indices(5, 1)
    N0 = s[iu] ** 2
    N0 = N0 * n / N0.min()
    out = []
    for _ in range(trials):
        S = np.zeros((5, 5))
        S[iu] = np.sqrt(np.maximum(r.poisson(N0), 1))
        t = np.sqrt(S[0, 1:])
        g = np.eye(4)
        for i in range(4):
            for j in range(i + 1, 4):
                g[i, j] = g[j, i] = (S[0, i + 1] + S[0, j + 1] - S[i + 1, j + 1]) / (2 * t[i] * t[j])
        q = from_gram(g)
        if q is not None:
            out.append(angles(q))
    out = np.array(out)
    return dict(rapidity=rap, smallest=n, truth=angles(p), mean=out.mean(0).tolist(), spread=out.std(0).tolist(), defined=len(out) / trials)


if __name__ == "__main__":
    R = [study(a, n, 1000, 1) for a in (0.7, 1.5) for n in (30, 300, 3000)]
    for x in R:
        print({k: (np.round(v, 4).tolist() if isinstance(v, list) else v) for k, v in x.items()})
    json.dump(R, open("data/toe_pass13136_turn4.json", "w"), indent=1)
