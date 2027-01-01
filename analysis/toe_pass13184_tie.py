"""Pass 13184 A: which group of nine stays light?  A 27 runs around the circle with the order three turn; its groups (l, qb, q) return with phases (0, 1/3, 2/3) + s/3: s = 0 leptons light, s = 2 antiquarks light, s = 1 quarks light.  Alone the three are equal.
 At the point of the families it meets the height X (in the lepton group): coupling mu d(27, 27, X).  For one height: l-l in 2 pairs, q-qb in 3 pairs (checked).
 left-handed propagator at the point (radius 1): S(p, f) = sinh(2 pi p) / (2 (cosh 2 pi p - cos 2 pi f)).  energy: -2 int d^4p/(2 pi)^4 sum_pairs log(1 + mu^2 S_i S_j); only differences are finite and used.
 check: the same difference from a list of 2 x 401 circle waves."""
import json
import numpy as np
import toe_pass13180_law as L
def S(p, f): c = np.exp(-2 * np.pi * p); return (1 - c * c) / (2 * (1 + c * c - 2 * c * np.cos(2 * np.pi * f)))
def pairs():
    x = L.e[L.ix(2, 2)]; M = np.einsum("ijk,k->ij", L.d, x); r = lambda A: int(np.linalg.matrix_rank(A)); g = [np.arange(9), np.arange(9, 18), np.arange(18, 27)]; return [[r(M[np.ix_(a, b)]) for b in g] for a in g], M
P = np.linspace(1e-4, 6, 6001)
def energy(s, mu, n=(2, 3)):
    f = [(k + s) / 3 for k in (0, 1, 2)]; ref = n[0] * np.log(1 + mu ** 2 / 4) + n[1] * np.log(1 + mu ** 2 / 4)
    y = n[0] * np.log(1 + mu ** 2 * S(P, f[0]) ** 2) + n[1] * np.log(1 + mu ** 2 * S(P, f[1]) * S(P, f[2])) - ref; return float(-2 * np.trapezoid(P ** 3 * y, P) / 8 / np.pi ** 2)
def check():
    n = np.arange(-20000, 20001); return max(abs(float((p / (p * p + (n + f) ** 2)).sum() / 2 / np.pi) - float(S(p, f))) for p in (.1, .5, 1.3) for f in (0, 1 / 3, .5))
if __name__ == "__main__":
    o = dict(ranks=pairs()[0], propagator_error=check(), energy={str(m): {k: energy(s, m) for k, s in (("leptons", 0), ("antiquarks", 2), ("quarks", 1))} for m in (.1, .3, 1., 3., 10.)}); print(json.dumps(o, indent=0)); json.dump(o, open("../data/toe_pass13184_tie.json", "w"), indent=1)
