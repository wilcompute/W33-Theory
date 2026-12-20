"""Pass 13007, part 11.  Rival with the same ingredients: Stech-Tavartkiladze (hep-ph/0311161, 0802.0894, 1003.0581), E6 x SO(3)_g: up = G real diagonal, down 6x6 [[m0 G + f22 A, f32 A], [f23 A, M G + f33 A]], A = i[a]x.
 Seesaw: m_d ~ G + f iA - s (iA)(G + h iA)^-1 (iA).  4 numbers (h = 0: a1..a3 with s absorbed, f) or 5 (h free), for the same 6 observables as our 4-number inverse form."""
from toe_pass13007_e6fit import *
def g(y, sg, s, full=False):
    R = np.array([Y["u"] * sg[0], Y["c"] * sg[1], Y["t"]]) / Y["t"]; x = sh(y); A = herm(np.zeros(3), x[:3]); h = x[4] if len(x) > 4 else 0.
    M = np.diag(R) + x[3] * A - s * A @ np.linalg.solve(np.diag(R) + h * A, A); U, sv, _ = np.linalg.svd(M); o = np.argsort(sv); l = np.log(sv[o] + 1e-30); V = U[:, o]; ab = abs(V) + 1e-30; c = math.sqrt(max(1 - ab[0, 2]**2, 1e-12)); gm = np.angle(-V[0, 0] * V[0, 2].conj() * V[1, 2] * V[1, 0].conj() * np.exp(-1j * v[3]))
    return np.r_[(l[1] - l[0] - LM[2]) / SM[2], (l[2] - l[1] - LM[3]) / SM[3], W @ np.array([math.log(ab[0, 1] / c) - v[0], math.log(ab[1, 2] / c) - v[1], math.log(ab[0, 2]) - v[2], gm])]
def jb(q):
    sg, s, n, sd = q; rng = np.random.default_rng(sd); B = (1e99,)
    for _ in range(120):
        try: b = least_squares(g, np.cbrt(rng.choice([-1, 1], n) * 10 ** rng.uniform([-6, -6, -6, -4, -3][:n], [0, 0, 0, 3, 3][:n])), args=(sg, s), x_scale="jac", max_nfev=100)
        except Exception: continue
        if 2 * b.cost < B[0]: B = (2 * b.cost, sh(b.x).tolist(), np.round(b.fun, 1).tolist())
    return n, s, sg, B
if __name__ == "__main__":
    O = {}
    with Pool(7) as P:
        for n, s, sg, B in P.imap_unordered(jb, [(sg, s, n, k) for n in (4, 5) for s in (1, -1) for sg in itertools.product([1, -1], [1, -1]) for k in range(4)]): O.setdefault(n, []).append((B[0], s, sg, B[1:]))
    for n in O: O[n].sort(key=lambda q: q[0]); print(n, "numbers:", O[n][0])
    json.dump({n: w[:4] for n, w in O.items()}, open(os.path.join(ROOT, "data", "toe_pass13007_stech.json"), "w"), indent=1)
