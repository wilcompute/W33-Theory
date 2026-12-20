"""Pass 13008, part 5.  E6 seesaw form with charged leptons: m_e = k (G + cf f iA - cs s (iA) G^-1 (iA)), simple factors (cf, cs), overall lepton scale k free (needed: equal-G scale gives m_tau/m_b near 1 instead of 1.33).  9 numbers for 13, as in our inverse form.  Also: what separates the two formulas."""
from toe_pass13008_rival import *
T0 = target(0); x0 = np.array(K[3][0]); LT = UN.LEPT
def fitj(cf, cs, te):
    best = (1e99,)
    for sg in itertools.product([1, -1], [1, -1]):
        for s in (1, -1):
            def f(y): x = sh(y); R, A, M = mat(x, sg, s); e = np.sort(np.linalg.svd(R + cf * x[3] * A - cs * s * A @ np.linalg.solve(R, A), compute_uv=False)); return np.r_[gg(y, sg, s, T0), (np.diff(np.log(e + 1e-30)) - LT) / te]
            for i in range(12):
                b = least_squares(f, np.cbrt(x0 * np.where(np.arange(4) == i % 4, -1, 1) * 10 ** (.3 * np.random.default_rng(i).normal(size=4) * (i > 3))), x_scale="jac", max_nfev=150)
                if 2 * b.cost < best[0]: x = sh(b.x); R, A, M = mat(x, sg, s); e = np.linalg.svd(R + cf * x[3] * A - cs * s * A @ np.linalg.solve(R, A), compute_uv=False)[0] / np.linalg.svd(M, compute_uv=False)[0]; best = (2 * b.cost, sg, s, x.tolist(), np.round(b.fun, 1).tolist(), float(e))
    return best
if __name__ == "__main__":
    O = {}
    for te in (.01, .03):
        for cf in (1, 3, 1 / 3):
            for cs in (1, -1, 2, -2, 3, -3, 4, -4): O[f"{cf:.3g},{cs},{te}"] = fitj(cf, cs, te)
        for k, b in sorted(((k, b) for k, b in O.items() if k.endswith(str(te))), key=lambda q: q[1][0])[:4]: print(k, "chi2 %.1f" % b[0], b[4], "m_tau/m_b at equal G %.3f" % b[5], flush=True)
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13008_rivaljoint.json"), "w"), indent=1)
