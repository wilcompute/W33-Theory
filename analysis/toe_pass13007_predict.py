"""Pass 13007, part 4.  Predictions of the 8-number quark model.  (a) |V_us| and gamma from masses, |V_ub|, |V_cb| (4 numbers, 4 inputs): all real solutions and Monte Carlo errors.  (b) the links: multiply S_c (or S_t) inside M_d by a free factor f; f = 1 is the shared-tensor statement.
 (c) one more condition, e.g. |A_u| = |mu|.  (d) alpha, beta, J at the best point.  (e) all-rows LOO."""
from toe_pass13007_clean import *
S0 = lambda sg, lm=LM: diag(np.array(sg, float), "u", 1, lm)
def ck(x, S):
    INV[:] = [1, 1]; r, V = obsq(*model(x, S, "u", [1, 1]), T0); return V
T0 = target(0)
def angs(V): a = np.angle(-V[2, 0] * V[2, 2].conj() * V[0, 2] * V[0, 0].conj()); b = np.angle(-V[1, 0] * V[1, 2].conj() * V[2, 2] * V[2, 0].conj()); g = np.angle(-V[0, 0] * V[0, 2].conj() * V[1, 2] * V[1, 0].conj()); return np.degrees([a, b, g])
def solve4(lm, cb, ub, sg, rng, n, x0=None):
    S = S0(sg, lm); O = []
    def f(x):
        INV[:] = [1, 1]; _, Hd = model(x, S, "u", [1, 1]); from toe_pass13006_shared import eig
        w, U = eig(Hd, 1); l = np.log(abs(w)); V = U   # up basis: order u,c,t = S order 1,c,t -> light index 0,1,2
        return [l[1] - l[0] - lm[2], l[2] - l[1] - lm[3], math.log(abs(V[1, 2]) + 1e-30) - math.log(cb), math.log(abs(V[0, 2]) + 1e-30) - math.log(ub)]
    for i in range(n):
        s = x0 if x0 is not None else np.cbrt(rng.choice([-1, 1], 4) * 10 ** rng.uniform([-6, -4, -4, -4], [1, 1.5, 1.5, 1.5]))
        try: b = least_squares(f, s, x_scale="jac", max_nfev=150)
        except Exception: continue
        if b.cost < 1e-16:
            V = ck(b.x, S); o = (abs(V[0, 1]), *angs(V))
            if not any(abs(o[0] - q[0][0]) < 1e-4 and abs(o[3] - q[0][3]) < .1 for q in O): O.append((o, b.x))
    return O
if __name__ == "__main__":
    rng = np.random.default_rng(0); np.set_printoptions(precision=4, suppress=True, linewidth=170); B = json.load(open(os.path.join(ROOT, "data", "toe_pass13007_clean_variants.json")))["('u', (1, 1))"]; sg, x = B[0][1], np.cbrt(B[0][3]); out = {}
    V = ck(x, S0(sg)); print("best: |V|\n", abs(V), "\nalpha beta gamma", angs(V), "residuals", res(x, S0(sg), "u", [1, 1], T0)); out["best"] = dict(absV=abs(V).tolist(), abg=angs(V).tolist())
    b = least_squares(res, x, args=(S0(sg), "u", [1, 1], T0), x_scale="jac"); C = np.linalg.inv(b.jac.T @ b.jac); print("rel errors mu, A_u, A_c, A_t", 3 * np.sqrt(np.diag(C)) / abs(b.x))
    v, W = T0; cov = np.linalg.inv(W.T @ W); us, cb, ub = [math.exp(v[0]), math.exp(v[1]), math.exp(v[2])]; print("targets (s12, s23, s13, gamma)", us, cb, ub, math.degrees(v[3]), "err", np.sqrt(np.diag(cov)))
    allb = [(s, o) for s in itertools.product([1, -1], [1, -1]) for o, _ in solve4(LM, cb, ub, s, rng, 400)]
    allb.sort(key=lambda q: q[1][0]); print("all solutions of the 4 inputs (signs, |Vus|, alpha, beta, gamma):"); [print("  ", s, np.round(o, 4)) for s, o in allb]; out["branches"] = [[s, list(map(float, o))] for s, o in allb]
    M = []
    for _ in range(400):
        l = np.array(LM) + SM * rng.normal(size=4); z = rng.multivariate_normal(v[:4], cov); O = solve4(l, math.exp(z[1]), math.exp(z[2]), sg, rng, 1, x)
        if O: M.append(O[0][0])
    M = np.array(M); print("MC n", len(M), "|Vus| %.4f +- %.4f   alpha %.1f +- %.1f  beta %.1f +- %.1f  gamma %.1f +- %.1f" % tuple(np.ravel(np.c_[M.mean(0), M.std(0)]))); out["mc"] = np.c_[M.mean(0), M.std(0)].tolist()
    print("corr(Vus, gamma)", np.corrcoef(M[:, 0], M[:, 3])[0, 1])
    for nm, j in (("S_c", 1), ("S_t", 2)):
        def rf(y): S = S0(sg); INV[:] = [1, 1]; D = S.copy(); D[j] *= y[4]; r = obsq(np.diag(S).astype(complex), herm(D + sh(y[0]), sh(y[1:4])), T0)[0]; return r[2:]
        c = least_squares(rf, np.r_[x, 1.], x_scale="jac"); e = math.sqrt(np.linalg.inv(c.jac.T @ c.jac)[4, 4]); z = least_squares(lambda y: rf(np.r_[y, 0.]), x, x_scale="jac"); print("free factor on", nm, "in M_d: %.3f +- %.3f, chi2 %.3f; without it chi2 %.2f" % (c.x[4], e, 2 * c.cost, 2 * z.cost)); out["factor_" + nm] = [c.x[4], e, 2 * c.cost, 2 * z.cost]
    S = S0(sg)
    CON = {"|A_u|=|mu|": lambda y: [y[0], y[0], y[1], y[2]], "mu=0": lambda y: [0, y[0], y[1], y[2]], "A_u=0": lambda y: [y[0], 0, y[1], y[2]], "A_c=0": lambda y: [y[0], y[1], 0, y[2]], "A_t=0": lambda y: [y[0], y[1], y[2], 0]}
    for k, f in CON.items():
        best = min((2 * least_squares(lambda y: res(np.array(f(y)), S0(s), "u", [1, 1], T0), q * np.abs(x[[0, 2, 3]] if k != "A_c=0" else x[[0, 1, 3]]), x_scale="jac", max_nfev=200).cost) for s in itertools.product([1, -1], [1, -1]) for q in itertools.product([1., -1.], repeat=3)); print("extra condition", k, "chi2 %.2f" % best); out[k] = best
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13007_predict.json"), "w"), indent=1, default=float)
