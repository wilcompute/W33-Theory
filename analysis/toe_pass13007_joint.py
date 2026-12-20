"""Pass 13007, part 6.  Joint fit of 13 charged-fermion numbers with 9: M_u = S, M_d = S + mu_d + i[A]x, M_e = c S + mu_e + i[A]x, light = common constant x inverse (the up type has its own constant).
 6 quark residuals (up masses exact) + 3 lepton (m_e/m_mu, m_mu/m_tau, m_tau/m_b).  Lepton theory error te on each logarithm.  Then: control with random lepton masses; delta_CP for a real neutrino matrix.  Parts: fit | control n | delta"""
from toe_pass13007_unify import *
from toe_pass13006_lepton import ang, dl, rot
from toe_pass13005_common import ddelta
SG = [(1, 1), (1, -1)]; FAC = {"1/3": 1/3, "1/2": .5, "2/3": 2/3, "1": 1, "3/2": 1.5, "2": 2, "3": 3, "4": 4}
X0 = np.cbrt(json.load(open(os.path.join(ROOT, "data", "toe_pass13007_clean_variants.json")))["('u', (1, 1))"][0][3])
def joint(c, te, L=LEPT, bt=BT, starts=24, seed=0, all_=False):
    B = []; rng = np.random.default_rng(seed)
    for sg in SG:
        S = S0(sg)
        def f(y): e = ev(herm(c * S + sh(y[4]), sh(y[1:4]))); d = ev(herm(S + sh(y[0]), sh(y[1:4]))); return np.r_[res(y[:4], S, "u", [1, 1], T0), (np.diff(np.log(e)) - L) / te, (math.log(e[2] / d[2]) - bt) / math.hypot(te, .012)]
        for m in [s * 10**t for s in (1, -1) for t in np.linspace(-4.5, -1.5, starts // 2)]:
            b = least_squares(f, np.r_[X0, np.cbrt(m)], x_scale="jac", max_nfev=150); z = (2 * b.cost, sg, sh(b.x).tolist(), np.round(b.fun, 2).tolist())
            if all_ and any(abs(z[0] - q[0]) < .02 and abs(z[2][4] - q[2][4]) < 1e-6 for q in B): continue
            B.append(z)
    B.sort(key=lambda q: q[0]); return B if all_ else B[0]
def Ue_of(c, sg, x): w, U = np.linalg.eigh(herm(c * S0(sg) + x[4], np.array(x[1:4]))); return U[:, np.argsort(1 / abs(w))]
def jc(sd):
    rng = np.random.default_rng(1000 + sd); L = LEPT + rng.uniform(-1.1, 1.1, 2); bt = BT + rng.uniform(-.7, .7); return sd, min(joint(c, .01, L, bt, 12)[0] for c in FAC.values())
if __name__ == "__main__":
    p = sys.argv[1]; np.set_printoptions(precision=5, suppress=True, linewidth=170); dst = lambda n: os.path.join(ROOT, "data", f"toe_pass13007_joint_{n}.json")
    if p == "fit":
        O = {}
        for k, c in FAC.items(): O[k] = [joint(c, te) for te in (.01, .03)]; print("factor", k, "chi2 (1%% / 3%%): %.1f / %.1f" % (O[k][0][0], O[k][1][0]), flush=True)
        b = joint(3., .01, all_=True)[:6]; O["best3"] = b
        for q in b: print("chi2 %.2f" % q[0], q[1], "mu_d, A_u, A_c, A_t, mu_e", np.array(q[2]), "residuals", q[3], "|U_e|", np.round(abs(Ue_of(3., q[1], q[2])), 3).tolist())
        w = []
        for c in np.linspace(2.8, 3.2, 41): w.append((joint(c, .01)[0], c))
        print("free factor: best", min(w), "chi2<+1 range", [round(c, 2) for x, c in w if x < min(w)[0] + 1]); O["free"] = w; json.dump(O, open(dst("fit"), "w"), indent=1)
    if p == "control":
        n = int(sys.argv[2])
        with Pool(8) as P: r = sorted(v for _, v in P.imap_unordered(jc, range(n)))
        t = min(joint(c, .01)[0] for c in FAC.values()); print("data", t, "random at least as good:", sum(v <= t for v in r), "of", n, "lowest", r[:8]); json.dump(dict(data=t, random=r), open(dst("control"), "w"))
    if p == "delta":
        rng = np.random.default_rng(2); O = []
        for q in joint(3., .01, all_=True):
            if q[0] > 12: continue
            U = Ue_of(3., q[1], q[2]); D = {}
            for s23 in (.45, .48, .56):
                for _ in range(150):
                    t = np.array([.3039, .0224, s23]); P = np.diag(rng.choice([1, -1], 3)); b = least_squares(lambda a: (ang(U.conj().T @ P @ rot(a)) - t) / [.0055, .00055, .015], rng.uniform(-math.pi, math.pi, 3), method="lm")
                    if b.cost < 1e-6: D.setdefault(s23, set()).add(round(dl(U.conj().T @ P @ rot(b.x))) % 360)
            print("chi2 %.2f mu_e %.5g" % (q[0], q[2][4]), {k: {d: round(ddelta(d), 1) for d in sorted(v)} for k, v in D.items()}); O.append([q[0], q[2][4], {k: sorted(v) for k, v in D.items()}])
        json.dump(O, open(dst("delta"), "w"), indent=1)
