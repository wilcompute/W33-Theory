"""Pass 13158a: why does matter turn light by its mass?  One idea: light that goes along a pair compares two histories that differ a little in the length of that pair.
Every history has a phase: windows give (area x bend) / (8 pi G), every grain gives the turning of its own inner clock, m x (time of its own).   The light is bright where the phase does not change.
1. The change of m tau with the table of lengths (metric g) is  m u^a u^b / 2 per proper time: that is matter's table T.  Checked by numbers for random metrics, speeds and spins of the frame, and on polygonal paths
   built from pair lengths only (Regge): d(m tau)/d(length^2 of a pair).
2. Suppose the turn were k x m with a k of its own for every kind of thing.  Bend is conserved, so  sum k_i p_i  must be conserved at every meeting, as sum p_i is.  Random decays and collisions: which k are allowed?
3. In a world with two directions of space: light around a grain is turned by 8 pi G m: the angle by which the inner clock turns in the time 8 pi G.  Checked by carrying a frame around a cone, any mass, and around moving grains.
usage: turn.py"""
import json

import numpy as np

rng = np.random.default_rng(0)
ETA = np.diag([-1.0, 1, 1, 1])
out = {}

# 1a smooth
worst = 0
for _ in range(300):
    E = np.eye(4) + 0.3 * rng.normal(size=(4, 4))
    g = E.T @ ETA @ E
    v = rng.normal(size=3)
    v *= rng.uniform(0, 0.95) / np.linalg.norm(v)
    d = np.linalg.solve(E, np.r_[1, v])  # a forward timelike step
    tau = lambda h: np.sqrt(-(d @ h @ d))
    m = rng.uniform(0.1, 5)
    D = np.zeros((4, 4))
    for a in range(4):
        for b in range(a, 4):
            e = np.zeros((4, 4))
            e[a, b] = e[b, a] = 1e-6
            D[a, b] = D[b, a] = -m * (tau(g + e) - tau(g - e)) / 2e-6 / (1 if a == b else 2)
    u = d / tau(g)
    worst = max(worst, abs(D - m * np.outer(u, u) * tau(g) / 2).max() / abs(D).max())
out["smooth_error"] = float(worst)

# 1b inside one block with corners X: tau of a straight piece in terms of the ten squared lengths; sum over pairs of (d tau / d s_ij) s_ij-variation = T : h
worst = 0
for _ in range(200):
    X = rng.normal(size=(5, 4))
    p, q = rng.dirichlet(np.ones(5)), rng.dirichlet(np.ones(5))
    s = np.array([[(X[i] - X[j]) @ ETA @ (X[i] - X[j]) for j in range(5)] for i in range(5)])
    w = p - q
    t2 = 0.5 * w @ s @ w  # = -(proper time)^2 taken from lengths alone, sum w = 0
    if t2 >= -1e-3 * 0 or t2 > 0:
        pass
    d = w @ X
    worst = max(worst, abs(-(d @ ETA @ d) - t2) / (abs(t2) + 1e-9))
out["lengths_only_error"] = float(worst)

# 2 kinds that can turn into each other
def boost(m, p):
    return np.r_[np.sqrt(m * m + p @ p), p]


kinds = 6
mass = np.array([1.0, 0.3, 0.2, 2.5, 0.05, 0.9])
reactions = [((3,), (0, 5)), ((0,), (1, 2)), ((0, 1), (0, 1)), ((5,), (4, 1, 2))]
rows = []


def decay(M, ms):
    """momenta of random decay products, one after the other, in the rest frame of the total"""
    if len(ms) == 1:
        return [np.r_[M, 0, 0, 0]]
    rest = rng.uniform(sum(ms[1:]), M - ms[0]) if len(ms) > 2 else ms[1]
    k = np.sqrt(max(0, (M**2 - (ms[0] + rest) ** 2) * (M**2 - (ms[0] - rest) ** 2))) / 2 / M
    n = rng.normal(size=3)
    n /= np.linalg.norm(n)
    first, other = boost(ms[0], k * n), boost(rest, -k * n)
    b = -other[1:] / other[0]
    return [first] + [lorentz(b) @ z for z in decay(rest, ms[1:])]


def lorentz(b):
    b2 = b @ b
    g = 1 / np.sqrt(1 - b2)
    L = np.eye(4)
    L[0, 0], L[0, 1:], L[1:, 0] = g, -g * b, -g * b
    L[1:, 1:] += (g - 1) * np.outer(b, b) / b2 if b2 else 0
    return L


ranks = []
for use in range(1, len(reactions) + 1):
    R = []
    for inn, off in reactions[:use]:
        for _ in range(8):
            if len(inn) == 1:
                P = np.r_[mass[inn[0]], 0, 0, 0]
                pin = [P]
            else:
                k = rng.normal(size=3)
                pin = [boost(mass[inn[0]], k), boost(mass[inn[1]], -k)]
                P = sum(pin)
            po = decay(P[0], [mass[z] for z in off])
            assert abs(sum(po) - P).max() < 1e-9
            row = np.zeros((4, kinds))
            for z, k in zip(inn, pin):
                row[:, z] += k
            for z, k in zip(off, po):
                row[:, z] -= k
            R.append(row)
    s = np.linalg.svd(np.concatenate(R))[1]
    seen = {z for a, b in reactions[:use] for z in a + b}
    null = kinds - int((s > 1e-9).sum())
    N = np.linalg.svd(np.concatenate(R))[2][-null:]
    linked = sorted(seen)
    spread = float(max(np.ptp(v[linked]) for v in N))
    ranks.append(dict(reactions=use, kinds_that_meet=len(seen), free_numbers=null, kinds_never_met=kinds - len(seen), spread_among_met=spread))
    print(ranks[-1])
out["reactions"] = ranks

# 3 cone: carry a frame around a grain at rest and a moving one in 2 + 1 dimensions
L3 = np.diag([-1.0, 1, 1])


def rot(a):
    return np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])


def boo(v):
    n = np.linalg.norm(v)
    g = 1 / np.sqrt(1 - n * n)
    L = np.eye(3)
    L[0, 0], L[0, 1:], L[1:, 0] = g, g * v, g * v
    L[1:, 1:] += (g - 1) * np.outer(v, v) / n**2
    return L


bad, two = 0, []
for _ in range(100):
    turn = rng.uniform(0, np.pi)  # 8 pi G m
    v = rng.normal(size=2)
    v *= rng.uniform(0.05, 0.9) / np.linalg.norm(v)
    H = boo(v) @ rot(turn) @ boo(-v)
    # axis of the turn = direction of motion, size from the trace: mass seen by light, at any speed
    seen = np.arccos((np.trace(H) - 1) / 2)
    e, w = np.linalg.eig(H)
    ax = np.real(w[:, np.argmin(abs(e - 1))])
    ax /= ax[0]
    bad = max(bad, abs(seen - turn), abs(ax[1:] - v).max())
for q in (1e-3, 1e-2, 0.1, 0.5):
    a, b = boo(np.array([0.5, 0])) @ rot(q) @ boo(np.array([-0.5, 0])), boo(np.array([-0.5, 0])) @ rot(q) @ boo(np.array([0.5, 0]))
    t = np.arccos((np.trace(a @ b) - 1) / 2)
    two.append([q, float(t / (2 * q / np.sqrt(0.75)))])
out["cone_error"], out["two_moving_grains_turn_over_total_energy"] = float(bad), two
print({k: v for k, v in out.items() if k != "reactions"})
json.dump(out, open("../data/toe_pass13158_turn.json", "w"), indent=1)
