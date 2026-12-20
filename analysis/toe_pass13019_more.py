"""Pass 13019, part 3.  (a) Two-loop theta diagrams where one loop is a gauge boson: an S-dependent segment then needs two v' insertions, f1 = x_u^2 v'^2/(k^2 + M_U^2); second segment from a scalar loop f2 = k^2/(k^2 + M_U^2).
     With fewer than two S-dependent segments the trace is Im Tr[M_D f(S) G(M_D)] = 0 exactly.  Bound: g^2 x_u^2/(16 pi^2)^2 max |Im Tr[M_D f1(S,k1) G(M_D,k) f2(S,k2)]| x 10 diagrams; and both loops gauge: g^4/(16pi^2)^2 with f1 f1.
 (b) Gauge origin of the up-type coupling: psi phi^+ X45 is the gaugino-type coupling sqrt2 g T^a; for the component U the canonical value is x_U = g_U.  Compare with the fitted/allowed range and the top mass prediction.
 (c) E8 -> SO(10) x SU(4): 248 = (45,1)+(1,15)+(10,6)+(16,4)+(16bar,4bar), 4 = 3+1 of a family SU(3): families and the Higgs 16 in one multiplet."""
import itertools, json, math, os
import numpy as np
from toe_pass13017_theta import fitted, ROOT
def gauge_bound(n=40000):
    S, MD, xu, xd, v = fitted("1e12"); md, V = np.linalg.eigh(MD); s = np.diag(S); rng = np.random.default_rng(0); a = b = z = 0
    for _ in range(n):
        k, k1, k2 = v * 10 ** rng.uniform(-1, 1, 3); G = V @ np.diag(md / (md**2 + k * k)) @ V.conj().T; f1, g1 = (np.diag((xu * v)**2 / (q * q + s**2)) for q in (k1, k2)); f2 = np.diag(k2**2 / (k2**2 + s**2)); a = max(a, abs(np.trace(MD @ f1 @ G @ f2).imag)); b = max(b, abs(np.trace(MD @ f1 @ G @ g1).imag)); z = max(z, abs(np.trace(MD @ f1 @ G).imag) / np.abs(MD).max() * np.abs(G).max()**-1)
    L = 1 / (16 * math.pi**2)**2; g2 = .30; return dict(one_gauge=10 * g2 * xu**2 * L * a, two_gauge=10 * g2 * g2 * L * b, one_segment_relative=z)
def e8():
    R = [tuple(v) for v in (np.array(c) for c in itertools.chain((tuple((s1 if i == a else s2 if i == b else 0) for i in range(8)) for a, b in itertools.combinations(range(8), 2) for s1 in (1, -1) for s2 in (1, -1)), (tuple(x / 2 for x in c) for c in itertools.product((1, -1), repeat=8) if np.prod(c) == 1)))]; from collections import Counter
    c = Counter()
    for r in R:
        a, b = r[:5], r[5:]; k = "16-type" if abs(a[0]) == .5 else "45" if not any(b) else "SU4" if not any(a) else "10x6"
        if k == "16-type": k = "(16,4)" if np.prod(np.sign(a)) > 0 else "(16bar,4bar)"
        c[k] += 1
    return dict(c)
if __name__ == "__main__":
    O = dict(theta=gauge_bound(), e8=e8(), gU={a: math.sqrt(4 * math.pi / a) for a in (42.3, 42.5, 46.2)}); MT = json.load(open(os.path.join(ROOT, "data", "toe_pass13010_top.json"))); r = .615 / .5108; k = sorted((float(q.split(",")[1]), v) for q, v in MT.items() if q.startswith("45+")); O["Mt_if_gauge"] = float(np.interp(r, *zip(*k))); print(O); json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13019_more.json"), "w"), indent=1)
