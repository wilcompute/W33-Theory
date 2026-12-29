"""Pass 13135a2: large turns.  (1) spinor matrices: carrying a spin-1/2 along three directions of motion 1->2->3->1 by pure
boosts gives a rotation whose half-angle is A/2, A = area of the triangle of directions; a vector turns by A.
(2) the same A from six event counts drawn with the right chance spread (Poisson, 2+1), smallest count n: how sure is it?"""
import json

import numpy as np
from toe_pass13135_spin import area, cosh3

sx, sz = np.array([[0, 1], [1, 0]], complex), np.array([[1, 0], [0, -1]], complex)


def point(eta, phi):
    return np.array([np.cosh(eta), np.sinh(eta) * np.cos(phi), np.sinh(eta) * np.sin(phi)])


def boost(a, b):
    """pure boost taking direction a to b, acting on two-component spinors of 2+1 (SU(1,1))"""
    g = [sz, sx @ sz * 1.0, 1j * sx]  # g0^2=1, g1^2=g2^2=-1 up to basis, anticommuting
    A = sum(v * m * s for v, m, s in zip(a, g, (1, -1, -1)))
    B = sum(v * m * s for v, m, s in zip(b, g, (1, -1, -1)))
    dot = a[0] * b[0] - a[1] * b[1] - a[2] * b[2]
    return (np.eye(2) + B @ A) / np.sqrt(2 * (1 + dot))


def matrices(seed=0):
    r = np.random.default_rng(seed)
    out = []
    for size in (0.5, 1.0, 2.0, 3.0, 4.0):
        p = [point(size, 2 * np.pi * k / 3 + 0.2 * r.random()) for k in range(3)]
        d = lambda a, b: a[0] * b[0] - a[1] * b[1] - a[2] * b[2]
        A = float(area(np.array([[d(p[0], p[1]), d(p[0], p[2]), d(p[1], p[2])]]))[0])
        M = boost(p[2], p[0]) @ boost(p[1], p[2]) @ boost(p[0], p[1])
        out.append([A, float(2 * np.arccos(np.clip(np.trace(M).real / 2, -1, 1)))])
    return out


def counts(n, eta, trials, seed):
    """three directions at mutual rapidity about eta, own times as short as possible with y1<y2<y3"""
    r = np.random.default_rng(seed)
    rho = eta / np.sqrt(3) * 1.1
    p = [point(rho, 2 * np.pi * k / 3) for k in range(3)]
    ch = p[0][0] * p[1][0] - p[0][1] * p[1][1] - p[0][2] * p[1][2]
    grow = 1.15 * (ch + np.sqrt(ch * ch - 1))
    Y = [p[0], p[1] * grow, p[2] * grow**2]
    s = lambda v: np.sqrt(v[0] ** 2 - v[1] ** 2 - v[2] ** 2)
    t = np.array([s(Y[0]), s(Y[1]), s(Y[2]), s(Y[1] - Y[0]), s(Y[2] - Y[0]), s(Y[2] - Y[1])])
    A = float(area(np.array([[ch] * 3]))[0])
    N = r.poisson(n * (t / t.min()) ** 3, (trials, 6))
    e = cosh3(*np.maximum(N, 1).T ** (1 / 3))
    ok = (e > 1).all(1)
    B = area(e[ok])
    B = B[np.isfinite(B)]
    return dict(smallest=n, largest=int(n * (t.max() / t.min()) ** 3), true=A, mean=float(B.mean()), spread=float(B.std()), defined=len(B) / trials)


if __name__ == "__main__":
    m = matrices()
    c = [counts(n, eta, 4000, 1) for eta in (1.0, 2.0) for n in (30, 300, 3000, 30000)]
    print("area / turn found with spinor matrices", np.round(m, 6).tolist())
    for x in c:
        print(x)
    json.dump(dict(spinor=m, counts=c), open("data/toe_pass13135_turn.json", "w"), indent=1)
