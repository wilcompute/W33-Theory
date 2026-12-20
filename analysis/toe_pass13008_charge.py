"""Pass 13008, part 2.  Does S couple to electric charge?  M_f = q_f S + mu_f + i t_f [A]x with one common light-mass constant for all three charged types: q = (2, 1, 3) for (u, d, e) is |electric charge| x 3 (= |hypercharge| of the singlet partners), t = (0, 1, 1).
 In the 13-number fit of Pass 13007 the up type had its own constant.  Here that constant is tied: light_u = r / (q_u S), r = x_u^2 / x_d^2 = 1.  Up masses enter with errors (m_u 3.5%, m_c 1%, m_t 1%); published m_u/m_d tension shown.
 13 observables; numbers: overall scale, S (3), mu_d, mu_e, A (3) minus the normalization = 8.  Also q_u free, and all (q_u, q_e) pairs from {1/3 .. 4}."""
from toe_pass13007_joint import *
EU, EC = .035, .015
def fitq(qu, qe, te=.01, free=False):
    best = (1e99,)
    for sg in SG:
        S1 = S0(sg)
        def f(y):
            S = S1 * np.array([1., math.exp(y[5]), math.exp(y[6])]); e = ev(herm(qe * S + sh(y[4]), sh(y[1:4]))); d = ev(herm(S + sh(y[0]), sh(y[1:4]))); k = math.exp(y[7]); q = math.exp(y[8]) if free else qu   # k: common constant (light = k / heavy), in units of m_b-normalised fit
            up = k / (q * np.abs(S)); r = res(y[:4], S, "u", [1, 1], T0); return np.r_[r[2:], np.log(k * np.array([d[1]]) / Y["s"]) / .01, r[0:2], (np.diff(np.log(e)) - LEPT) / te, (math.log(e[2] / d[2]) - BT) / math.hypot(te, .012), np.log(up / [Y["u"], Y["c"], Y["t"]]) / [EU, EC, .012]]
        k0 = Y["s"] / ev(herm(S1 + sh(X0[0]), sh(X0[1:4])))[1]
        for m in [s * 10**t for s in (1, -1) for t in np.linspace(-4.5, -1.5, 8)]:
            y = np.r_[X0, np.cbrt(m), 0, 0, math.log(k0)]; y = np.r_[y, math.log(qu)] if free else y
            b = least_squares(f, y, x_scale="jac", max_nfev=120)
            if 2 * b.cost < best[0]: best = (2 * b.cost, sg, b.x.tolist(), np.round(b.fun, 1).tolist(), math.exp(b.x[8]) if free else qu)
    return best
if __name__ == "__main__":
    np.set_printoptions(precision=3, suppress=True, linewidth=170); O = {}
    for te in (.01, .03):
        for nm, a in (("charge rule 2:1:3", (2, 3)), ("B-L 1:1:3", (1, 3)), ("3:1:3", (3, 3)), ("5/2:1:3", (2.5, 3)), ("2:1:1", (2, 1)), ("2:1:2", (2, 2))): b = fitq(*a, te); O[f"{nm} te={te}"] = b; print(te, nm, "chi2 %.1f" % b[0], b[3], flush=True)
        b = fitq(2., 3., te, True); O[f"free te={te}"] = b; print(te, "q_u free: chi2 %.1f q_u/q_d = %.3f" % (b[0], b[4]), b[3], flush=True)
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13008_charge.json"), "w"), indent=1)
