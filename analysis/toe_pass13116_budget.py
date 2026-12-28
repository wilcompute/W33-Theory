"""Pass 13116c: how long can the reversible gravity counter run?  (their rule: volume mu = 1/(a b), d87f84fd0)

(1) Overwriting mu forgets: bits lost per update on an n-step logarithmic grid of rates.
(2) Order of operations matters.  Integer leapfrog for (log a, log b) with a register m = -(log a + log b):
      naive     : each step writes the new m into a FRESH register           -> one used register per step
      uncompute : clear m, step (a,b), write m again                          -> one register for ever
    Both are bijections; the second is run forward and back exactly.
(3) Cosmic numbers: updates per Planck cell inside the horizon against the horizon's entropy.
"""
import json, numpy as np
from math import log2, pi


def lost(n):
    c = np.convolve(np.ones(n), np.ones(n)); p = c / n**2; return 2 * log2(n) + float((p * np.log2(p)).sum())


def machine(steps, uncompute, M=2**16, seed=1):
    rng = np.random.default_rng(seed); s = [int(v) for v in rng.integers(0, M, 4)]; s0 = list(s); m = [-(s[0] + s[1]) % M]; m0 = list(m)
    force = lambda u, v, w: (u * v + (w * w) // 7 + 3) % M     # any function at all: momenta kicks need no inverse
    def fwd():
        a, b, p, q = s; w = m[-1]
        p = (p + force(a, b, w)) % M; q = (q + force(b, a + 1, w)) % M
        if uncompute: m[-1] = (m[-1] + a + b) % M; assert m[-1] == 0
        a, b = (a + p) % M, (b + q) % M
        if uncompute: m[-1] = (m[-1] - a - b) % M
        else: m.append(-(a + b) % M)
        s[:] = [a, b, p, q]
    def back():
        a, b, p, q = s
        if uncompute: m[-1] = (m[-1] + a + b) % M; assert m[-1] == 0
        else: assert m.pop() == -(a + b) % M
        a, b = (a - p) % M, (b - q) % M
        if uncompute: m[-1] = (m[-1] - a - b) % M
        w = m[-1]; p = (p - force(a, b, w)) % M; q = (q - force(b, a + 1, w)) % M; s[:] = [a, b, p, q]
    for _ in range(steps): fwd()
    used = len(m); mid = list(s)
    for _ in range(steps): back()
    return dict(steps=steps, uncompute=uncompute, registers_used=used, returned_exactly=s == s0 and m == m0, moved=mid != s0)


def cosmic():
    lp = 1.616e-35; H = 67.4e3 / 3.0857e22; R = 2.998e8 / (H * 0.685**.5); S = pi * R**2 / lp**2; V = 4 * pi / 3 * R**4
    cell = (V / S)**.25; used = 3.1e104
    return dict(horizon_radius_m=R, blank_budget_nats=S, planck_cell_updates_per_horizon_time=V / lp**4, waste_allowed_per_update=S / (V / lp**4), one_record_per_cell_size_m=cell, size_over_sqrt_R_lP=cell / (R * lp)**.5, entropy_today_nats=used, share_used=used / S)


if __name__ == "__main__":
    out = dict(bits_lost_per_overwrite={n: lost(n) for n in (2, 4, 16, 256, 4096)}, machine=[machine(5000, u) for u in (False, True)], cosmic=cosmic())
    json.dump(out, open("data/toe_pass13116_budget.json", "w"), indent=1); print(json.dumps(out, indent=1))
