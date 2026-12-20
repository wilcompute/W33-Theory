"""Pass 13014, part 7.  (a) the best fit at v' = 9e10 (or TOE_VP): free c again;  (b) its neutrino matrix M_nu = k E U_e^T C_u U_e E (no new number except the scale);  (c) control: random m_mu/m_e, all forms (c in 7 values) ;  (d) double beta decay for real mixing."""
from toe_pass13014_joint import *
from toe_pass13014_pmns import eigs, nuobs, chi
def nu(o):
    y = np.array(o["y"]); L, xu, sg, sp, c, s = o["q"][:6]; S, M = mats(y[:8], sg); m, mu, A, r = unpack(y[:8]); w, U = eigs(np.diag(c * S) + s * dt(A * np.array([sp, 1, 1]))); Cu = np.array([Y["u"], Y["c"], YT / math.sqrt(1 - (YT / o["x3"]["u"])**2)]); ob, mm, V, _ = nuobs(U, Cu, o["eps"]); c2, rr = chi(ob, mm); return dict(chi2=c2, s12=ob[0], s13=ob[1], s23=ob[2], ratio=rr, m3_over_k=float(mm[2]), vprime_times_eta=.4 * 174.**2 * 1e9 * mm[2] / (.0505 * 1.25), Ue=np.round(U, 4).tolist())
def bb():
    O = {}; s12, s13 = .3039, .0224; U = [(1 - s12) * (1 - s13), s12 * (1 - s13), s13]
    for m1 in (0., .001, .003, .006, .01): m = [m1, math.sqrt(m1**2 + 7.49e-5), math.sqrt(m1**2 + 2.513e-3)]; O[m1] = sorted({round(1e3 * abs(U[0] * m[0] + a * U[1] * m[1] + b * U[2] * m[2]), 2) for a in (1, -1) for b in (1, -1)})
    return O
def ctl(q):
    sd, c = q; rng = np.random.default_rng(700 + sd); LT = np.array([LEPT[0] + rng.uniform(-1.5, 1.5), LEPT[1]]); RG.LEG.clear(); RG.LEG.update(FULL); best = 9e9
    for sp in (1, -1):
        y0 = start(3e16, .55, .0105, (1, 1))
        try: best = min(best, 2 * least_squares(lambda z: F(z, 3e16, .55, (1, 1), sp, c, 1., 0., 1., LT=LT), y0, x_scale=XS, diff_step=1e-5, max_nfev=30).cost)
        except Exception: pass
    return sd, c, best
if __name__ == "__main__":
    O = {}; tag = os.environ.get("TOE_VP", "9e10"); print("v' =", tag, "y:", {k: f"{v:.3g}" for k, v in Y.items()})
    with Pool(8) as P:
        A = P.map(jf, [(3e16, xu, sg, sp, 3., 1., 0., 1., .01, f) for xu in (.55,) for sg in SG for sp in (1, -1) for f in ("", "c")], chunksize=1)
        for o in A:
            if "chi2" not in o: print(o); continue
            o["nu"] = nu(o) if not o["extra"] else None; print(o["q"][2:4], f"chi2 {o['chi2']:.1f} c {np.round(o['extra'], 3)}+-{np.round(o['extra_err'], 3)} k {o['k']:.3f} x_d {o['xd']:.4f} eps {o['eps']:.3f} gamma {o['abg'][2]:.1f} M_D {[f'{x:.1e}' for x in o['M']['d']]} M_Delta {[f'{x:.1e}' for x in o['M']['e']]}", {k: v for k, v in (o["nu"] or {}).items() if k != "Ue"})
        O["fits"] = A
        if tag == "9e10":
            C = P.map(ctl, [(sd, c) for sd in range(40) for c in (1., 1.5, 2., 2.5, 3., 3.5, 4.)], chunksize=2); B = np.array([min(x[2] for x in C if x[0] == sd) for sd in range(40)]); B3 = np.array([x[2] for x in C if x[1] == 3.]); O["control"] = dict(any=B.tolist(), c3=B3.tolist()); print("control: chi2 <= 2.5 / 3.5 with any c:", (B <= 2.5).sum(), (B <= 3.5).sum(), "with c = 3:", (B3 <= 2.5).sum(), (B3 <= 3.5).sum(), "of 40")
    O["bb"] = bb(); print("m_ee (meV) for real mixing:", O["bb"]); json.dump(O, open(os.path.join(ROOT, "data", f"toe_pass13014_more_{tag}.json"), "w"), indent=1, default=float)
