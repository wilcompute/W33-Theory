"""Pass 13163a: the sum over all repairs of space, with the size of the world as clock.
Smallest honest example: a closed world of size a with resting matter M, an even push L and one wave h (a true quantum thing).
Rule of the world (no energy left over):   -g p_a^2 / 2a + [M + L a^3 - k a/(2g) + H_wave(a)] = 0 ,   H_wave = p^2 / 2a^3 + a q^2 h^2 / 2 .
 (i)  sum over everything: one direction has the wrong sign, the weight grows without bound.
 (ii) size as clock:  i dPsi/da = K(a) Psi ,  K = sqrt(2a [ ... ] / g).   Good if and only if [ ... ] is positive.
 (iii) the wave as clock instead: K^2 has negative parts.
usage: size.py"""
import json

import numpy as np

D = 60


def ops(D):
    A = np.diag(np.sqrt(np.arange(1, D)), 1)
    return A, (A + A.T) / np.sqrt(2), (A - A.T) / (1j * np.sqrt(2))


def wave_energy(a, q, s):
    """in the fixed basis with h = s x"""
    _, x, p = ops(D + 12)
    H = (p @ p).real / (2 * a**3 * s**2) + a * q**2 * s**2 * (x @ x) / 2
    return H[:D, :D]


def rest(a, M, L, k, g):
    return M + L * a**3 - k * a / (2 * g)


def evolve(g, M, q, a0, a1, n, how, start=0, L=0.0, k=0.0):
    s = (1 / (q * a0**2)) ** 0.5
    psi = np.zeros(D, complex)
    psi[start] = 1
    low = np.inf
    da = (a1 - a0) / n
    for j in range(n):
        a = a0 + (j + 0.5) * da
        w, v = np.linalg.eigh(wave_energy(a, q, s))
        R = rest(a, M, L, k, g)
        low = min(low, (R + w[0]) / R if R > 0 else -1)
        if how == "clock":
            r = np.sqrt((2 * a * (R + w) / g).astype(complex))
        else:  # the usual way: the world is a stage, no reaction
            r = np.sqrt(2 * a * R / g) + w * np.sqrt(a / (2 * g * R))
        psi = v @ (np.exp(1j * r * da) * (v.conj().T @ psi))
    return psi, low


if __name__ == "__main__":
    out = dict(rows=[])
    q, a0, a1 = 6.0, 1.0, 3.0
    for weight in (4, 16, 64, 256, 1024):  # how much heavier the world is than one quantum of the wave
        M = weight * q
        g = 2.0 / M  # keeps the pace of growth the same
        A, la = evolve(g, M, q, a0, a1, 600, "clock", 2)
        B, _ = evolve(g, M, q, a0, a1, 600, "stage", 2)
        pa, pb = abs(A) ** 2, abs(B) ** 2
        # what does a second quantum cost?  the counted rate at size 2
        f = lambda n: np.sqrt(2 * 2 * (M + (n + 0.5) * q / 2) / g)
        r = (f(2) - f(1)) / (f(1) - f(0))
        out["rows"].append(dict(weight=weight, norm=float(pa.sum()), distance_from_stage=float(abs(pa - pb).sum() / 2), second_quantum=float(1 - r)))
        print(out["rows"][-1])
    # (i) signs of the plain sum and (iii) the wave as clock
    a = np.linspace(0.05, 8, 400)
    d = a[1] - a[0]
    P2 = (np.diag(np.full(400, 2.0)) - np.diag(np.ones(399), 1) - np.diag(np.ones(399), -1)) / d**2
    M, g = 16 * q, 2.0 / (16 * q)
    K2 = 2 * (g * np.diag(a**1.5 / np.sqrt(2) / a**0.5) @ P2 @ np.diag(a**1.5 / np.sqrt(2) / a**0.5) - np.diag(a**3 * (M + a * q**2 * 0.05**2 / 2)))
    w = np.linalg.eigvalsh((K2 + K2.T) / 2)
    out["wave_as_clock_negative_share"] = float((w < 0).mean())
    # a world that turns back: closed, without even push
    k = 1.0
    turn = [float(x) for x in a if rest(x, 4.0, 0.0, k, 0.5) + q / x / 2 <= 0][:1]
    stay = min(rest(x, 4.0, 0.3, k, 0.5) for x in a)
    out["turning_world_clock_stops_at"] = turn
    out["pushed_world_lowest"] = float(stay)
    print({k: v for k, v in out.items() if k != "rows"})
    json.dump(out, open("../data/toe_pass13163_size.json", "w"), indent=1)
