"""Pass 13015, part 1.  Neutrino angles with separate masses for the partners T (triplets) and S0 (singlet, same 54 weight as U).
 Exact tree level (toe_pass13013_so10 normalisation, C_u = 2 x^2 v'/M_U for M_Q = M_U):
     M_nu = v^2 x^2 [ 1/2 M_T^-1 + (4/3 M_S + 2 M_T)^-1 ]      (check: M_T = M_S = M gives 4/5 x^2/M = 2/5 y_u)
 M_S = S (up basis).  M_T = mu_T + s S + t Q, with Q built from the SAME arrow A: symmetric product d (4 sign choices are 2: relative sign to the lepton one) or v v^T.
 Light lepton doublet: U_e and E = diag(1,1,eps) from the joint quark-lepton fit (Pass 13014), nothing free.
 3 numbers (mu_T, s, t) for 4 observables (three angles, mass ratio); the scale gives v'.  delta = 0 or 180 is computed.  Controls: random arrows in Q; shuffled data."""
from toe_pass13014_joint import *
from toe_pass13014_pmns import eigs, chi, E5, RM
def leptonside(i):
    o = [z for z in json.load(open(os.path.join(ROOT, "data", "toe_pass13014_joint_fit.json"))) if z["q"][0] == 3e16 and z["q"][1] == .55 and z["q"][7] == 1.][i]; y = np.array(o["y"]); sg, sp, c, s = o["q"][2:6]; S, M = mats(y[:8], sg); m, mu, A, r = unpack(y[:8]); A = A / m[0]; S = S / m[0]; w, U = eigs(np.diag(c * S) + s * dt(A * np.array([sp, 1, 1]))); return dict(S=S, A=A, sp=sp, U=U, eps=o["eps"], sg=sg)
def mnu(p, Ls, Q): MT = p[0] * np.eye(3) + p[1] * np.diag(Ls["S"]) + p[2] * Q; G = .5 * np.linalg.inv(MT) + np.linalg.inv(4/3 * np.diag(Ls["S"]) + 2 * MT); E = np.diag([1, 1, Ls["eps"]]); return E @ Ls["U"].T @ G @ Ls["U"] @ E
def obs_(M):
    w, V = np.linalg.eigh(M); o = np.argsort(abs(w)); w, V = w[o], V[:, o]
    if abs(w[1])**2 - abs(w[0])**2 > abs(w[2])**2 - abs(w[1])**2: pass
    a = V**2; s13 = a[0, 2]; ob = np.array([a[0, 1] / (1 - s13), s13, a[1, 2] / (1 - s13)]); r = math.sqrt(max(w[1]**2 - w[0]**2, 1e-300) / max(w[2]**2 - w[0]**2, 1e-300)); J = V[0, 0] * V[1, 1] * V[0, 1] * V[1, 0]; c12, s12_, c23, s23_, s3 = math.sqrt(1 - ob[0]), math.sqrt(ob[0]), math.sqrt(1 - ob[2]), math.sqrt(ob[2]), math.sqrt(s13); cd = (V[1, 0]**2 - s12_**2 * c23**2 - c12**2 * s23_**2 * s13) / (2 * s12_ * c23 * c12 * s23_ * s3 + 1e-300); return ob, r, (0 if cd > 0 else 180), w
def resn(p, Ls, Q, data=(E5[0], RM[0])):
    try: ob, r, d, w = obs_(mnu(p, Ls, Q))
    except np.linalg.LinAlgError: return np.full(4, 1e3)
    z = np.r_[(ob - data[0]) / E5[1], (r - data[1]) / RM[1]]; return np.nan_to_num(z, nan=1e3, posinf=1e3, neginf=1e3)
def best(Ls, Q, n, seed, data=(E5[0], RM[0]), fixed=None):
    rng = np.random.default_rng(seed); B = []; s1 = lambda: rng.choice([-1, 1]); Qn = Q / np.abs(Q).max()
    for _ in range(n):
        p0 = np.array([s1() * 10 ** rng.uniform(-5.5, -.5), s1() * 10 ** rng.uniform(-3, 1), s1() * 10 ** rng.uniform(-5.5, 0)]); u = np.arcsinh(p0 / 1e-7); f = lambda u: resn(1e-7 * np.sinh(u) if fixed is None else np.where(np.isnan(fixed), 1e-7 * np.sinh(u), fixed), Ls, Qn, data)
        try: b = least_squares(f, u, max_nfev=150, loss="soft_l1", f_scale=30.); b = least_squares(f, b.x, max_nfev=150)
        except Exception: continue
        B.append((2 * b.cost, (1e-7 * np.sinh(b.x)).tolist()))
    B.sort(key=lambda z: z[0]); O = []
    for c, p in B:
        if c > 60 and O: break
        if any(np.allclose(p, q[1], rtol=.03) for q in O): continue
        ob, r, d, w = obs_(mnu(p, Ls, Qn)); O.append((c, p, ob.tolist(), r, d, w.tolist()))
        if len(O) > 5: break
    return O
def forms(Ls):
    A = Ls["A"]; return {"d same": dt(A * [Ls["sp"], 1, 1]), "d opposite": dt(A * [-Ls["sp"], 1, 1]), "vv": np.outer(A, A), "none": np.zeros((3, 3)) + np.diag([0, 0, 1e-30])}
def job(q): i, nm, n, sd = q; Ls = leptonside(i); return q, best(Ls, forms(Ls)[nm], n, sd)
def ctl(q):
    i, sd = q; Ls = leptonside(i); rng = np.random.default_rng(4000 + sd); a = np.array([1, .04, .004])[rng.permutation(3)] * 10 ** rng.normal(0, .5, 3) * rng.choice([1, -1], 3); D = (np.array([rng.uniform(.05, .95), 10 ** rng.uniform(-2.5, -.5), rng.uniform(.05, .95)]), 10 ** rng.uniform(-1.5, -.1)); x = best(Ls, dt(a), 60, sd); y = best(Ls, dt(Ls["A"] * [Ls["sp"], 1, 1]), 60, sd, D); return q, x[0][0] if x else 9e9, y[0][0] if y else 9e9
if __name__ == "__main__":
    kY = 1.; O = {}
    with Pool(8) as P:
        R = P.map(job, [(i, nm, 60, s) for i in range(4) for nm in ("d same", "d opposite", "vv") for s in range(2)], chunksize=1)
        for q, B in R: O.setdefault(f"{q[0]} {q[1]}", []).extend(B)
        for k in O:
            O[k].sort(key=lambda z: z[0]); Ls = leptonside(int(k[0])); print(k, "signs", Ls["sg"], Ls["sp"], "eps %.3f" % Ls["eps"])
            for c, p, ob, r, d, w in O[k][:3]: print(f"    chi2 {c:.1f} mu_T,s,t {np.array(p)} s12,s13,s23 {np.round(ob, 3)} ratio {r:.3f} delta {d} masses/m3 {np.round(np.array(w) / abs(w[2]), 3)}")
        C = P.map(ctl, [(i, s) for i in range(4) for s in range(20)], chunksize=2); a = np.array([c[1] for c in C]); b = np.array([c[2] for c in C]); O["control"] = dict(arrow=a.tolist(), data=b.tolist()); print("control, chi2 < 3 / 10: random arrow", (a < 3).sum(), (a < 10).sum(), " random data", (b < 3).sum(), (b < 10).sum(), "of", len(a))
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13015_nu.json"), "w"), indent=1, default=float)
