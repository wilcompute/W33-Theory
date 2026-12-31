"""Pass 13162e: two charged grains, no outside field.   Light = numbers on the links of an N^3 closed world; a grain on its way drops exactly the flow that its phase  e * (sum of link numbers on the way)  asks for, and the same phase bends its way.
Every tick is a chain of exact small motions (splitting of Kraus, Kormann, Morrison, Sonnendruecker 2017), so the message rule (flow out = charge) can never fail.    usage: own.py"""
import json

import numpy as np

N = 24
SPIN = 3800
BODY = [np.array([u, v, 0.0]) for u in np.arange(-0.875, 1, 0.25) for v in np.arange(-0.875, 1, 0.25)]  # a grain of the size of two links: hides the grid from its own field


def d(F, ax):
    return np.roll(F, -1, ax) - F


def b(F, ax):
    return F - np.roll(F, 1, ax)


def hat(x):
    i = int(np.floor(x))
    f = x - i
    return ((i % N, 1 - f), ((i + 1) % N, f))


def rho(X, q):
    r = np.zeros((N,) * 3)
    for x, c in ((np.asarray(x) + o, c / len(BODY)) for x, c in zip(X, q) for o in BODY):
        for i, u in hat(x[0]):
            for j, v in hat(x[1]):
                for k, w in hat(x[2]):
                    r[i, j, k] += c * u * v * w
    return r - r.mean()


def rest_field(X, q):
    k = 2 * np.pi * np.fft.fftfreq(N)
    l = 2 * (3 - np.cos(k)[:, None, None] - np.cos(k)[None, :, None] - np.cos(k)[None, None, :])
    l[0, 0, 0] = 1
    f = np.fft.fftn(rho(X, q)) / l
    f[0, 0, 0] = 0
    f = np.fft.ifftn(f).real
    return np.array([-d(f, a) for a in range(3)])


def pieces(x0, x1):
    """way along one axis cut at the texts: (cell, share of length)"""
    s = np.sign(x1 - x0)
    out = []
    while abs(x1 - x0) > 1e-15:
        c = int(np.floor(x0)) if s > 0 else int(np.ceil(x0)) - 1
        e = min(x1, c + 1) if s > 0 else max(x1, c)
        out.append((c % N, e - x0))
        x0 = e
    return out


def push(E, x, a):
    """the number per link seen by the grain: constant along the link, linear across"""
    o = [m for m in range(3) if m != a]
    s = 0.0
    for i, u in hat(x[o[0]]):
        for j, v in hat(x[o[1]]):
            ix = [0, 0, 0]
            ix[a], ix[o[0]], ix[o[1]] = int(np.floor(x[a])) % N, i, j
            s += u * v * E[(a, *ix)]
    return s


def world(X, q, m, V, dt, steps, every=10, whole=False):
    X, V, q = np.array(X, float), np.array(V, float), np.array(q, float)
    E, B = rest_field(X, q), np.zeros((3,) + (N,) * 3)
    if whole:  # in a closed world a pair that was drawn apart leaves an even field behind; without it the pair would feel the world's edge-lessness
        E -= ((q[:, None] * X).sum(0) / N**3)[:, None, None, None]
    rows = []

    def move(a, h):
        o, c = (a + 1) % 3, (a + 2) % 3
        for g in range(len(q)):
            x0 = X[g, a]
            x1 = x0 + h * V[g, a]
            for w_ in BODY:
                Y = X[g] + w_
                qq = q[g] / len(BODY)
                for cell, s in pieces(x0 + w_[a], x1 + w_[a]):
                    for i, u in hat(Y[o]):
                        for j, v in hat(Y[c]):
                            ix = [0, 0, 0]
                            ix[a], ix[o], ix[c] = cell, i, j
                            E[(a, *ix)] -= qq * s * u * v
                    # turning by the magnetic numbers on faces: linear along their own axis, constant in the face
                    for ax, other, sign in ((c, o, -1), (o, c, 1)):
                        for k, w in hat(Y[ax]):
                            ix = [0, 0, 0]
                            ix[a], ix[ax], ix[other] = cell, k, int(np.floor(Y[other])) % N
                            V[g, other] += sign * qq / m * s * w * B[(ax, *ix)]
            X[g, a] = x1

    def light_e(h):
        for g in range(len(q)):
            V[g] += h * q[g] / m * np.array([np.mean([push(E, X[g] + o, a) for o in BODY]) for a in range(3)])
        for a in range(3):
            B[a] -= h * (d(E[(a + 2) % 3], (a + 1) % 3) - d(E[(a + 1) % 3], (a + 2) % 3))

    def light_b(h):
        for a in range(3):
            E[a] += h * (b(B[(a + 2) % 3], (a + 1) % 3) - b(B[(a + 1) % 3], (a + 2) % 3))

    for n in range(steps + 1):
        if n % every == 0:
            left = sum(b(E[a], a) for a in range(3)) - rho(X, q)
            rows.append(dict(t=n * dt, X=X.tolist(), V=V.tolist(), message=float(abs(left).max()), energy=float((E**2).sum() / 2 + (B**2).sum() / 2 + m * (V**2).sum() / 2), waves=float((B**2).sum() / 2)))
        chain = [lambda h: move(0, h), lambda h: move(1, h), lambda h: move(2, h), light_b]
        for f in chain:
            f(dt / 2)
        light_e(dt)
        for f in chain[::-1]:
            f(dt / 2)
    return rows


if __name__ == "__main__":
    out = {}
    c = N / 2
    m = 60.0
    for name, q in (("equal", (1, 1)), ("opposite", (1, -1)), ("one free", (1, 0))):
        res = []
        for r in (4, 6, 8):
            R = world([[c - r / 2, c, c + 0.5], [c + r / 2, c, c + 0.5]], q, m, np.zeros((2, 3)), 0.25, 60)
            t = np.array([z["t"] for z in R])
            x = np.array([z["X"] for z in R])
            sep = x[:, 1, 0] - x[:, 0, 0]
            pull = 2 * np.polyfit(t**2, (sep - r) / 2, 1)[0] * m
            res.append(dict(r=r, push=float(pull), message=max(z["message"] for z in R), energy_drift=float(np.ptp([z["energy"] for z in R])), moving=float(R[-1]["energy"] and m * (np.array(R[-1]["V"]) ** 2).sum() / 2)))
        out[name] = res
    f = [rest_field([[c - r / 2, c, c + 0.5]], [1]) for r in (4, 6, 8)]
    g = np.array([np.mean([push(F, np.array([c + r / 2, c, c + 0.5]) + o, 0) for o in BODY]) for F, r in zip(f, (4, 6, 8))])
    out["law"] = g.tolist()
    # a tied pair running round each other, light and all
    r, v = 6.0, float(np.sqrt((abs(g[1]) + 6 / N**3) * 3 / m))  # speed of a round way
    R = world([[c - 3, c, c + 0.5], [c + 3, c, c + 0.5]], (1, -1), m, [[0, -v, 0], [0, v, 0]], 0.5, SPIN, 10, True)
    x = np.array([z["X"] for z in R])
    s = x[:, 1] - x[:, 0]
    out["round"] = dict(turns=float(np.unwrap(np.arctan2(s[:, 1], s[:, 0]))[-1] / 2 / np.pi), distance=[float(np.linalg.norm(s, axis=1).min()), float(np.linalg.norm(s, axis=1).max())], message=max(z["message"] for z in R), energy=[R[0]["energy"], float(np.ptp([z["energy"] for z in R]))], waves=R[-1]["waves"], path=s[:, :2].tolist())
    json.dump(out, open("../data/toe_pass13162_own.json", "w"))
    out["round"].pop("path")
    print(json.dumps(out, indent=1))
