"""Pass 13011, part 8.  Predictions with full running.  Parts:
 sheet   : drop |V_us| and gamma from the fit, predict them (and alpha, beta) with errors, at several couplings and L
 c       : profile of the lepton factor c, S along a free direction (r free, x_e/x_d free), te = 1%
 control : random lepton masses, same freedom (c in 8 simple values, mu_e free, x_e/x_d within 10% prior)
 proton  : family pattern of gauge-boson proton decay, all families in SO(10) 16s aligned in SO(3) space: A(l, d') = (U_e^+ U_d)_{l d'} + V_{u d'} U_e1l^* (X and X' degenerate)"""
from toe_pass13011_hyper import *
def loose():
    v, W = T0; C = np.linalg.inv(W.T @ W); K = C[np.ix_([1, 2], [1, 2])]; w = np.linalg.inv(np.linalg.cholesky(K)); Wn = np.zeros((4, 4)); Wn[np.ix_([1, 2], [1, 2])] = w; return v, Wn
def jsheet(q):
    xu, xd, L, y0, sg = q; T = loose(); x = dict(u=xu, d=xd); f = lambda y: obs(Run(x, mats(y, sg)[1], L), T)[0]; b = least_squares(f, np.array(y0), x_scale=np.r_[.05, .05, .05, .002, .002, .004, .01, .05], diff_step=1e-5, max_nfev=60)
    def p(y): V = obs(Run(x, mats(y, sg)[1], L))[1]; return np.r_[abs(V[0, 1]), angs(V)]
    J = b.jac[np.abs(b.jac).sum(1) > 0]; C = np.linalg.inv(J.T @ J); p0 = p(b.x); D = np.array([(p(b.x + h) - p(b.x - h)) / (2 * 2e-5) for h in np.eye(8) * 2e-5]).T; return q[:3], 2 * b.cost, p0.tolist(), np.sqrt(np.diag(D @ C @ D.T)).tolist(), (D @ C @ D.T).tolist()
def jprof(q): c, xu, rat = q; o = je(((xu, xu * rat, 2e17), c, .01, False))[1]; return c, xu, o and o["chi2"], o and o["xe_xd"]
def jctl(sd):
    rng = np.random.default_rng(5000 + sd); LT = (LEPT, BT) if sd < 0 else (LEPT + rng.uniform(-1.1, 1.1, 2), BT + rng.uniform(-.7, .7)); best = (9e9,); L, xu, xd = 2e17, .55, .6
    for c in (1/3, .5, 2/3, 1, 1.5, 2, 3, 4):
        o = je(((xu, xd, L), c, .01, False, LT))[1]
        if o: s = o["chi2"] + (math.log(o["xe_xd"]) / .1)**2; best = min(best, (s, c, o["xe_xd"]))
    return sd, best
def proton(o):
    y, sg = np.array(o["y"]), o["sg"]; m = np.exp(y[:3]); S = m * np.array([1, *sg]); A = sh(y[4:7]) * m[0]; Ud = np.linalg.eigh(herm(S + sh(y[3]) * m[0], A)); Ue = np.linalg.eigh(herm(3 * S + sh(y[8]) * m[0], A)); Ud, Ue = (u[1][:, np.argsort(1 / abs(u[0]))] for u in (Ud, Ue))
    M = Ue.conj().T @ Ud + np.outer(Ue[0].conj(), Ud[0]); mp, mK, mpi = .938, .498, .135; W = {"pi0": (.131, 0, mpi), "K0": (.103, 1, mK)}; G = {}
    for i, l in enumerate(("e", "mu")):
        for k, (w, d, mm) in W.items(): G[f"{l}+ {k}"] = abs(M[i, d])**2 * w**2 * (1 - mm**2 / mp**2)**2
    n = G["e+ pi0"]; return {k: float(v / n) for k, v in G.items()}, abs(Ue).round(3).tolist()
if __name__ == "__main__":
    p = sys.argv[1]; np.set_printoptions(precision=4, suppress=True, linewidth=170); dst = os.path.join(ROOT, "data", f"toe_pass13011_{p}.json")
    if p == "sheet":
        S = json.load(open(os.path.join(ROOT, "data", "toe_pass13011_scan.json"))); Q = [(o["xu"], o["xd"], o["L"], o["y"], o["sg"]) for o in S if o["xu"] in (.55, .7, .9) and o["xd"] in (.4, .7, 1.)]
        with Pool(8) as P: R = P.map(jsheet, Q)
        for (a, b, L), c, v, e, _ in R: print(f"xu {a} xd {b} L {L:.0e} chi2 {c:.2f}  Vus {v[0]:.4f}+-{e[0]:.4f}  alpha {v[1]:.1f}+-{e[1]:.1f} beta {v[2]:.1f}+-{e[2]:.1f} gamma {v[3]:.1f}+-{e[3]:.1f}")
        json.dump(R, open(dst, "w"), indent=1, default=float)
    if p == "c":
        with Pool(8) as P: R = P.map(jprof, [(c, x, 1.09) for x in (.55, .8) for c in np.round(np.arange(2.7, 3.25, .05), 2)], chunksize=1)
        for r in R: print(r)
        json.dump(R, open(dst, "w"), default=float)
    if p == "control":
        n = int(sys.argv[2]); R = []
        with Pool(8) as P:
            for r in P.imap_unordered(jctl, range(-1, n)): R.append(r); (r[0] < 0 or r[1][0] < 30) and print(r, flush=True)
        d = [r[1][0] for r in R if r[0] < 0][0]; print("data", d, "as good:", sum(r[1][0] <= d for r in R if r[0] >= 0), "of", n, "lowest", sorted(r[1][0] for r in R if r[0] >= 0)[:6]); json.dump(R, open(dst, "w"), default=float)
    if p == "proton":
        O = [o for o in json.load(open(os.path.join(ROOT, "data", "toe_pass13011_hyper.json"))) if o["r0"] == .5 and o["prior"] == .1 and o["chi2_data"] < 12]; R = []
        for o in O: g, U = proton(o); R.append((o["xu"], o["L"], g)); print(o["xu"], o["L"], {k: round(v, 4) for k, v in g.items()}, "|U_e|", U)
        json.dump(R, open(dst, "w"), indent=1)
