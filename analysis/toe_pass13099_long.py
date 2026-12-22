"""Pass 13099: the partner masses of toe_pass13099_masses on long tori C (large Im t).  Sections are products of theta functions with random zeros (sum 0) and random size,
so the 12 singular fibres and the three U positions spread along the tube."""
import json, math, os
import numpy as np
from multiprocessing import Pool
import toe_pass13099_masses as M
def lth(z, t):
    """theta_1 up to a constant, |Im z| <= Im t"""
    q = np.exp(2j * np.pi * t); u = np.exp(2j * np.pi * z); o = (u**.5 - u**-.5)
    for n in range(1, 12): o = o * (1 - q**n * u) * (1 - q**n / u)
    return o
def pts(r, n, t): z = r.uniform(-.5, .5, n) + t * r.uniform(-.5, .5, n); z[-1] = -z[:-1].sum(); return z
def sec(z, t, zs):
    o = 1.
    for a in zs: o = o * lth(z - a, t) / lth(z, t)
    return o
def one(q):
    s, T = q; r = np.random.default_rng(s); t = 1j * T; x, y, a = pts(r, 2, t), pts(r, 3, t), pts(r, 4, t); cx, cy, ca = (r.normal() + 1j * r.normal() for _ in range(3)); L = r.normal(0, 2) ; V = []
    for b in y:
        b = b - np.round(b.imag / T) * t; X = cx * math.exp(2 * L) * sec(b, t, x); A = ca * math.exp(4 * L) * sec(b, t, a); B = -X**3 - A * X
        try: V.append(M.area(A, B))
        except Exception: return None
    V = np.sort(np.array(V))[::-1]; return (.5 * math.log(V[0] / V[1]), .5 * math.log(V[1] / V[2])) if V[2] > 0 and np.isfinite(V).all() else None
if __name__ == "__main__":
    out = []
    with Pool(6) as P:
        for T in (1, 4, 8, 16, 32):
            R = np.array([o for o in P.map(one, [(s, T) for s in range(4000)], chunksize=100) if o]); tot = R.sum(1); d = dict(ImT=T, n=len(R), median_total=float(np.median(tot)), frac_total_above_12=float((tot > 12.3).mean()), frac_match=float(((abs(R - 6.165) < .6).all(1)).mean())); out.append(d); print(d, flush=True)
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "toe_pass13099_long.json"), "w"), indent=1)
