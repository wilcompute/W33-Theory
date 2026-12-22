"""Pass 13093: three small results used in papers/toe.
 A. smooth matter curves on a del Pezzo base that give exactly three families, for SU(n) covers, n = 3, 4, 5 (gauge group E6, SO(10), SU(5)).  Complete list.
 B. symmetric matrices: sum |M_aa| >= s3 - s2 - s1, so the shared partner matrix cannot have a zero diagonal.
 C. class-A Tian-Yau texture + left-right parity is exactly antisymmetric, the shape i[a]x of the flavour fit."""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
def curves(n):
    """N = lam (D^2 + n h) = 3, h = c1.D >= 1, D^2 = 2g - 2 + h; so 2 lam ((n + 1) h + 2g - 2) = 6 and the search below is finite and complete.
    lam is half-integer for odd n.  d = c1^2 >= 1 with the Hodge index bound d D^2 <= h^2."""
    out = []
    for h in range(1, 9):
        for g in range(0, 9):
            x = (n + 1) * h + 2 * g - 2; s = 2 * g - 2 + h
            if x <= 0 or 6 % x or (n % 2 and (6 // x) % 2 == 0) or s > h * h: continue
            out.append(dict(c1D=h, genus=g, D2=s, lam=6 // x / 2, max_c1sq=9 if s <= 0 else min(9, h * h // s)))
    return out
def bound(trials=4000, seed=1):
    r = np.random.default_rng(seed); w = 9e9
    for _ in range(trials):
        A = r.normal(size=(3, 3)) + 1j * r.normal(size=(3, 3)); A = A + A.T; A *= 10 ** r.uniform(-3, 1, (3, 3)); A = np.triu(A) + np.triu(A, 1).T; s = np.linalg.svd(A)[1]; w = min(w, (abs(np.diag(A)).sum() - (s[0] - s[1] - s[2])) / s[0])
    return float(w)
def class_a(trials=200, seed=2):
    """six couplings with r = -1; parity makes left and right wave-function factors equal.  Returns the largest symmetric part."""
    r = np.random.default_rng(seed); w = 0; u = 9e9
    for _ in range(trials):
        v = r.normal(size=3); E = np.array([[0, v[2], -v[1]], [-v[2], 0, v[0]], [v[1], -v[0], 0]]); L, R = np.diag(np.exp(r.normal(size=3))), np.diag(np.exp(r.normal(size=3))); a, b = L @ E @ L, L @ E @ R
        w = max(w, abs(a + a.T).max() / abs(a).max()); u = min(u, abs(b + b.T).max() / abs(b).max())
    return float(w), float(u)
if __name__ == "__main__":
    e = 1.898e-3; o = dict(curves={G: curves(n) for n, G in ((3, "E6"), (4, "SO(10)"), (5, "SU(5)"))}, bound_min=bound(), class_a=class_a(), equal_step_diagonal=1 - e - e * e)
    for G, c in o["curves"].items(): print(G, c)
    print("B: smallest slack", o["bound_min"], " equal steps need sum|S_aa|/S3 >=", o["equal_step_diagonal"]); print("C: symmetric part with parity, smallest without:", o["class_a"])
    json.dump(o, open(os.path.join(HERE, "..", "data", "toe_pass13093.json"), "w"), indent=1)
