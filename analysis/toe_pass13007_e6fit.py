"""Pass 13007, part 9.  E6-like model as its own fit: only down quarks (and charged leptons) have partners.  Rows (d_L, D_L), columns (d^c, D^c): [[R v, a R v], [b R V, (g R + mu + i[A]x) V]], R = real diagonal up mass matrix (direct).
 Light mass matrix with full partner mixing: the heavy row vector is integrated out exactly (v << V): m m^+ = v^2 Z (1 - K^+ (K K^+)^-1 K) Z^+, Z = (R, a R), K = (b R, M).
 Versions: a = b = g = 1 (4 numbers) ; g = 0 (4) ; a b free (5).  Only the products a/b ratio matter."""
from toe_pass13007_clean import *
from toe_pass13005_common import Y
T0 = target(0); v, W = T0
def light(Z, K): q, _ = np.linalg.qr(K.conj().T); ZP = Z - (Z @ q) @ q.conj().T; U, s, _ = np.linalg.svd(ZP); o = np.argsort(s); return s[o], U[:, o]
def f(y, sg, ver, T=T0, full=False):
    R = np.array([Y["u"] * sg[0], Y["c"] * sg[1], Y["t"]]) / Y["t"]; x = sh(y); a = x[4] if ver == "ab" else 1.; g = 0. if ver == "g0" else 1.; M = herm(g * R + x[0], x[1:4]); s, U = light(np.hstack([np.diag(R), a * np.diag(R)]).astype(complex), np.hstack([np.diag(R), M]))
    l = np.log(s + 1e-30); V = U; ab = abs(V) + 1e-30; c = math.sqrt(max(1 - ab[0, 2]**2, 1e-12)); gm = np.angle(-V[0, 0] * V[0, 2].conj() * V[1, 2] * V[1, 0].conj() * np.exp(-1j * T[0][3])); r = np.r_[(l[1] - l[0] - LM[2]) / SM[2], (l[2] - l[1] - LM[3]) / SM[3], T[1] @ np.array([math.log(ab[0, 1] / c) - T[0][0], math.log(ab[1, 2] / c) - T[0][1], math.log(ab[0, 2]) - T[0][2], gm])]
    return (r, s) if full else r
def job(q):
    sg, ver, sd = q; rng = np.random.default_rng(sd); n = 5 if ver == "ab" else 4; B = (1e99,)
    for _ in range(50):
        try: b = least_squares(f, np.cbrt(rng.choice([-1, 1], n) * 10 ** rng.uniform(-6, 1, n)), args=(sg, ver), x_scale="jac", max_nfev=100)
        except Exception: continue
        if 2 * b.cost < B[0]: B = (2 * b.cost, sh(b.x).tolist(), np.round(b.fun, 1).tolist())
    return ver, sg, B
if __name__ == "__main__":
    O = {}
    with Pool(4) as P:
        for ver, sg, B in P.imap_unordered(job, [(sg, v_, s) for v_ in ("1", "g0", "ab") for sg in itertools.product([1, -1], [1, -1]) for s in range(4)]): O.setdefault(ver, []).append((B[0], sg, B[1:]))
    for k in O: O[k].sort(key=lambda q: q[0]); print(k, O[k][0])
    json.dump({k: w[:4] for k, w in O.items()}, open(os.path.join(ROOT, "data", "toe_pass13007_e6fit.json"), "w"), indent=1)
