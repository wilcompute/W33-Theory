"""Pass 13013, part 2.  Fits with the loop factors of complete multiplets (toe_pass13013_so10.py): legs + vertices
   a_u = 3/2 K_u - 1/6 K_d,  a_d = 1/2 K_d - 1/2 K_u,  a_e = K_e - 3/8 K_u     (before: a_u = K_u/2 - 3/2 K_d, a_d = K_d/2 - 3/2 K_u).
 x_d = x_e exactly (one 10).  Lepton matrix in two versions:
   arrow : M_e = r (c S + mu_e + i A)                  (c = 3; not available from 45 and 54 vacua in the masses)
   real  : M_e = r (c S + mu_e + t v v^T), v = A/|A|   (the symmetric second-order term; charged leptons conserve CP)"""
import toe_pass13011_rge as RG
from toe_pass13011_single import *
FULL = dict(u=dict(u=1.5, d=-1/6), d=dict(d=.5, u=-.5), e=dict(e=1., u=-.375))
def lepton(S, y, A, r, m0, c, kind):
    if kind == "arrow": return r * herm(c * S + sh(y[8]) * m0, A)
    v = A / np.linalg.norm(A); return r * (np.diag(c * S + sh(y[8]) * m0) + sh(y[9]) * m0 * np.outer(v, v)).astype(complex)
def fr13(y, x, rat, L, sg, c, te, kind, fixr=None):
    S, M = mats(y, sg); m, mu, A, r = unpack(y); M["e"] = lepton(S, y, A, r, m[0], c, kind); R = Run(dict(u=x[0], d=x[1], e=x[1] * rat), M, L); q = obs(R)[0]; e = light(R.C["e"])[0]; b = light(R.C["d"])[0][2]
    return np.r_[q, (np.diff(np.log(e)) - LEPT) / te, (math.log(e[2] / b) - BT) / math.hypot(te, .012)], R
def j13(q):
    RG.LEG.clear(); RG.LEG.update(FULL); xu, xd, rat, L, c, te, kind = q; B = []; rng = np.random.default_rng(1)
    for sg in SG:
        _, y0, _ = quark(xu, xd, L, sg); S, _ = mats(y0, sg); m, mu, A, r = unpack(y0); kt = r
        w = lambda p: np.sort(1 / abs(np.linalg.eigvalsh(lepton(S, np.r_[y0, p], A, 1., m[0], c, kind)))) / np.sort(1 / abs(np.linalg.eigvalsh(herm(S + mu, A))))[2] * rat**2; st = []
        for _ in range(60):
            p = np.cbrt(rng.choice([-1, 1], 2) * 10 ** rng.uniform([-5, -4], [-1.5, .5]))[:1 if kind == "arrow" else 2]
            g = lambda p: np.r_[np.diff(np.log(w(p))) - LEPT, .3 * (math.log(w(p)[2]) - BT)]
            try: b = least_squares(g, p, x_scale="jac", max_nfev=100)
            except Exception: continue
            if not any(np.allclose(b.x, z[1], rtol=1e-2) for z in st): st.append((b.cost, b.x))
        for _, p in sorted(st, key=lambda z: z[0])[:4]:
            try: b = least_squares(lambda z: fr13(z, (xu, xd), rat, L, sg, c, te, kind)[0], np.r_[y0, p], x_scale=np.r_[.05, .05, .05, .002, .002, .004, .01, .05, .003, [] if kind == "arrow" else .01], diff_step=1e-5, max_nfev=40)
            except Exception: continue
            f, R = fr13(b.x, (xu, xd), rat, L, sg, c, te, kind); _, V, k, xx = obs(R); B.append(dict(xu=xu, xd=xd, rat=rat, L=L, c=c, te=te, kind=kind, sg=sg, chi2=2 * b.cost, quark=float((f[:10]**2).sum()), res=np.round(f, 2).tolist(), abg=angs(V).tolist(), Vus=abs(V[0, 1]), r=math.exp(b.x[7]), mu_e=sh(b.x[8]), mu_d=sh(b.x[3]), t=sh(b.x[9]) if kind != "arrow" else None, A=sh(b.x[4:7]).tolist(), y=b.x.tolist(), xu_v=xx))
    return min(B, key=lambda b: b["chi2"]) if B else None
def show13(o): print(f"{o['kind']} c {o['c']} L {o['L']:.0e} xu {o['xu']} xd {o['xd']} xe/xd {o['rat']} te {o['te']}: chi2 {o['chi2']:.1f} (quarks {o['quark']:.1f}) gamma {o['abg'][2]:.1f} Vus {o['Vus']:.4f} r {o['r']:.2f} mu_e/mu_d {o['mu_e'] / o['mu_d']:.2f} t {o['t'] and round(o['t'], 4)} res {o['res'][10:]}", flush=True)
if __name__ == "__main__":
    n = sys.argv[1]
    if n == "arrow": J = [(.55, xd, k, L, 3., .01, "arrow") for L in (3e16, 2e17) for xd in (.4, .8) for k in (1., 1.03, 1.06, 1.1)] + [(.8, xd, 1., 3e16, 3., .01, "arrow") for xd in (.4, 1., 1.4)]
    if n == "real": J = [(.55, xd, 1., 3e16, c, .01, "real") for xd in (.4, .8) for c in (-3, -2, -1.5, -1, -.67, 0, .5, .67, 1, 1.5, 2, 2.5, 3, 4)]
    O = []
    with Pool(8) as P:
        for o in P.imap(j13, J):
            if o: O.append(o); show13(o)
    json.dump(O, open(os.path.join(ROOT, "data", f"toe_pass13013_fit_{n}.json"), "w"), indent=1, default=float)
