"""Pass 13181 C: who reads the checks?  A heat bath.  Slab of unbroken Z3 force between two height planes (13180 code.py), w links thick, L x L wide.  Each broken check costs energy 1; single registers flip with the heat-bath rule.  No one looks or decides.
 value: sum of the links along a line through the slab (one three-valued number).  Faults on links; broken loops cost energy.
 phase: changed when a charge crosses from plane to plane.  charges cost energy 1 each, free to enter and leave at the planes.  (a first version read the phase only at moments without charges, which hides losses when it is hot; corrected.)
 measured: number of sweeps until the stored number, read after cooling to zero, is lost (half of the runs).  usage: repair.py"""
import json, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from numba import njit
@njit(cache=True)
def dE_link(s, x, y, z, d, k, w, L):                                      # change of energy when link s[d,x,y,z] += k ; d=0 across the slab, 1,2 inside planes.  planes 0 and w: in-plane links are tied by heights
    e = 0
    if d and (x == 0 or x == w):
        v = s[d, x, y, z]; e += int((v + k) % 3 != 0) - int(v != 0)
    for a in range(3):
        if a == d: continue
        for side in (0, -1):
            X = x + side * (a == 0); Y = (y + side * (a == 1)) % L; Z = (z + side * (a == 2)) % L
            if X < 0 or (a == 0 and X >= w): continue
            p = s[d, X, Y, Z] + s[a, X + (d == 0), (Y + (d == 1)) % L, (Z + (d == 2)) % L] - s[d, X + (a == 0), (Y + (a == 1)) % L, (Z + (a == 2)) % L] - s[a, X, Y, Z]; q = p + (k if side == 0 else -k); e += int(q % 3 != 0) - int(p % 3 != 0)
    return e
@njit(cache=True)
def sweep(s, w, L, b, n):
    for _ in range(n * (w + 2 * (w + 1)) * L * L):
        r = np.random.randint(0, w + 2 * (w + 1)); d = 0 if r < w else 1 + (r - w) % 2; x = r if d == 0 else (r - w) // 2; y = np.random.randint(0, L); z = np.random.randint(0, L); k = np.random.randint(1, 3); e = dE_link(s, x, y, z, d, k, w, L)
        if e <= 0 or np.random.random() < np.exp(-b * e): s[d, x, y, z] = (s[d, x, y, z] + k) % 3
@njit(cache=True)
def value_life(w, L, b, tmax, step, seed):
    np.random.seed(seed); s = np.zeros((3, w + 1, L, L), np.int64); t = 0
    while t < tmax:
        sweep(s, w, L, b, step); t += step; c = s.copy(); sweep(c, w, L, 50., 30); h = np.zeros(3)
        for y in range(L):
            for z in range(L): h[c[0, :w, y, z].sum() % 3] += 1
        if np.argmax(h) != 0: return t
    return tmax + 1
@njit(cache=True)
def psweep(q, f, w, L, b, n):                                             # charge q on w-1 inner layers; a move along a link carries k units; f counts units through the first layer
    for _ in range(n * (w + 2 * (w - 1)) * L * L):
        r = np.random.randint(0, w + 2 * (w - 1)); d = 0 if r < w else 1 + (r - w) % 2; x = r if d == 0 else (r - w) // 2; y = np.random.randint(0, L); z = np.random.randint(0, L); k = np.random.randint(1, 3); e = 0; Y = (y + (d == 1)) % L; Z = (z + (d == 2)) % L; i, j = (x - 1, x) if d == 0 else (x, x)
        if i >= 0: e += int((q[i, y, z] - k) % 3 != 0) - int(q[i, y, z] != 0)
        if j < w - 1: e += int((q[j, Y, Z] + k) % 3 != 0) - int(q[j, Y, Z] != 0)
        if e <= 0 or np.random.random() < np.exp(-b * e):
            if i >= 0: q[i, y, z] = (q[i, y, z] - k) % 3
            if j < w - 1: q[j, Y, Z] = (q[j, Y, Z] + k) % 3
            if d == 0 and x == 0: f = (f + k) % 3
    return f
@njit(cache=True)
def phase_life(w, L, b, tmax, step, seed):
    np.random.seed(seed); q = np.zeros((w - 1, L, L), np.int64); f = 0; t = 0
    while t < tmax:
        f = psweep(q, f, w, L, b, step); t += step; c = q.copy(); g = f
        for _ in range(4000):
            if not c.any(): break
            g = psweep(c, g, w, L, 50., 1)
        if g != 0: return t
    return tmax + 1
def job(a):
    kind, T, w, L = a; n = 24
    R = [value_life(w, L, 1 / T, 3000, 20, s) if kind == "value" else phase_life(w, L, 1 / T, 3000, 1 if T > .2 else 5, s) for s in range(n)]; return dict(kind=kind, T=T, w=w, L=L, median=float(np.median(R)), kept=float(np.mean(np.array(R) > 3000)))
if __name__ == "__main__":
    value_life(2, 3, 1., 2, 1, 0); phase_life(2, 3, 1., 2, 1, 0); J = [("value", T, L, L) for T in (.5, .58, .66, .8) for L in (4, 6, 8)] + [("phase", T, L, L) for T in (.15, .2, .25, .35, .5) for L in (4, 6, 8)]; J.sort(key=lambda a: -a[2])
    with ProcessPoolExecutor(3) as ex: R = list(ex.map(job, J))
    R.sort(key=lambda r: (r["kind"], r["T"], r["L"])); [print(r) for r in R]; json.dump(R, open("../data/toe_pass13181_repair.json", "w"), indent=1)
