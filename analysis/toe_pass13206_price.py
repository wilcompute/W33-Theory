"""Pass 13206 J: two prices.
 1. strings wrapped on a curve as the small source.  charges under the partial symmetry of V (S has charge 1 and degree -1, V/S charge -4 and degree +1, the glue psi charge 5):  three matter particles +5, a mass term 0.  the vacuum weight of a degree one curve vanishes like psi and is neutral in total, so exp(-T) carries -5.  then exp(-T)*(three matter) is neutral: allowed.  exp(-T)*mass needs one more psi.
    fast proton decay: |lambda' lambda''| < 1e-27 (m/100 GeV)^2  (standard squark exchange bound).
 2. the knobs as luck: m_c/m_t from the exact 3x2 block found by the parallel track (reciprocal_dimer_memory_20270102/flavor): [[sqrt2 e, 2 f],[sqrt2 a, 0],[0, 2 c]]."""
import json, math
import numpy as np
def charge(n_S, n_Q, deg): return n_S - 4 * n_Q - 5 * deg
def bound(m): return 1e-27 * (m / 100) ** 2
def scalar(s, y): return 100 * s * y / math.sqrt(1e-27)
def ct(a, c, e, f): B = np.zeros((len(a), 3, 2)); r = 2 ** .5; B[:, 0, 0], B[:, 0, 1], B[:, 1, 0], B[:, 2, 1] = r * e, 2 * f, r * a, 2 * c; x = np.linalg.svd(B, compute_uv=False); return x[:, 1] / x[:, 0]
def luck(w, n=400000, lim=.0034, seed=0): r = np.random.default_rng(seed); x = r.normal(size=(4, n)) * 10 ** (w * r.uniform(-1, 1, (4, n))); return float((ct(*x) < lim).mean())
if __name__ == "__main__":
    o = dict(charges=dict(mass=charge(4, 1, 0), three_matter=charge(5, 0, 0), three_matter_with_string=charge(5, 0, 1)), source=2e-3, rows=[])
    for y in (1., .01):
        for m in (1e7, 1e8): o["rows"].append(dict(y=y, m=m, largest=math.sqrt(bound(m)) / y))
        o["rows"].append(dict(y=y, needs_scalar=scalar(2e-3, y))); print("y_b", y, "largest source at 1e7, 1e8 GeV: %.1e %.1e" % tuple(r["largest"] for r in o["rows"][-3:-1]), "source 2e-3 needs scalars above %.1e GeV" % scalar(2e-3, y))
    o["luck"] = {str(w): luck(w) for w in (0, 1, 2)}; print(o["charges"], "chance of a charm that light, strengths spread over 0, +-1, +-2 powers of ten:", o["luck"]); json.dump(o, open("../data/toe_pass13206_price.json", "w"), indent=1)
