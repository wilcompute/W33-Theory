"""Pass 12994, part 2: patterns in the recovered rays. (a) equal down sizes at points 1,2; (b) right angle at point 2: |G13| = |G12 G23|.
 Monte Carlo over inputs; control = same test with random CKM/mass inputs (how often do the patterns appear by chance?)."""
import json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
from toe_pass12994_rays import rays, shape, I
rg = np.random.default_rng(3)
def feat(V, s, m):
    r = rays(V, s, m)
    if r is None: return None
    W, a, b = r; G = W.conj().T @ W; n1, n2 = np.sqrt(1 - abs(G[0, 1]) ** 2), np.sqrt(1 - abs(G[1, 2]) ** 2); t = (G[0, 2] - G[0, 1] * G[1, 2]) / (n1 * n2) * np.exp(-1j * np.angle(G[0, 1] * G[1, 2]))
    return np.array([b[0] / b[1], np.degrees(np.angle(t)), abs(t), *shape(W)[0], b[2] / b[1], a[1] / a[0], a[2] / a[1]])
def inputs(wide=False):
    if wide:  # broad prior: ratios log-uniform within a factor 3, mixings within a factor 3, any phase
        f = lambda: np.exp(rg.uniform(-np.log(3), np.log(3))); m = I.M * np.array([[f(), f(), 1], [f(), f(), 1]]); return I.mixing(min(.225 * f(), .9), .0435 * f(), .0039 * f(), rg.uniform(0, np.pi)), m
    m = I.M * np.exp(rg.normal(size=(2, 3)) * [[.25, .05, 0], [.06, .04, 0]]); m[0, 0] = m[0, 1] * 600 * np.exp(rg.normal() * .2); m[1, 0] = m[1, 1] * 20.2 * np.exp(rg.normal() * .05)
    return I.mixing(.225 * np.exp(rg.normal() * .004), .0435 * np.exp(rg.normal() * .02), .0039 * np.exp(rg.normal() * .05), np.radians(65.9 + 3 * rg.normal())), m
if __name__ == "__main__":
    out = {}; print("b1/b2, turn angle at point 2 [deg], |t|, angles 12 13 23, b3/b2, a2/a1, a3/a2")
    for i in (0, 3, 4, 7, 8, 11, 12, 15):
        F = np.array([f for f in (feat(*[x if k else x for k, x in enumerate((lambda q: (q[0], I.PAIRS[i], q[1]))(inputs()))]) for _ in range(800)) if f is not None]); p = np.percentile(F, [16, 50, 84], axis=0); out[str(i)] = p.tolist(); print(i, I.PAIRS[i], len(F)); print(np.round(p[:, :7], 3))
    hit = n = 0; e = [0, 0]
    for _ in range(6000):
        V, m = inputs(True); f = [feat(V, I.PAIRS[i], m) for i in (3, 4, 11, 12)]; f = [x for x in f if x is not None]
        if not f: continue
        n += 1; A = [abs(np.log(abs(x[0]))) < .06 for x in f]; B = [abs(abs(x[1]) - 90) < 8 for x in f]; e[0] += any(A); e[1] += any(B); hit += any(p and q for p, q in zip(A, B))
    out["control"] = dict(n=n, equal_sizes=e[0] / n, right_angle=e[1] / n, both=hit / n); print("chance rates (any of 4 branches):", out["control"])
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12994_patterns.json"), "w"), indent=1)
