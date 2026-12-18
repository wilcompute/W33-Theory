"""Pass 12982, parts 1, 2, 4: Higgs Parity at low energy.
 (1) FAIR flavour comparison: hyperparameters are marginalised over a prior, not optimised.  9 quark observables (7 ratios/mixings + y_t, y_b at v').
     Plain sampling found 1 parity model in 5e7 draws, so the marginal probability is computed by adaptive importance sampling (Gaussian mixture proposal, tempered windows).
     Control: the no-parity value must agree with plain sampling, 323 hits in 6e6 draws = 5.4e-5.
 (2) neutron EDM from accepted parity models.  Two-loop W_R-gluon term of Hall-Harigaya 1803.08119 App. C:
       c_ij ~ kappa sum_ab x^u_ia x^d*_jb x^u*_ka x^d_kb f_ab / (M^u_a (M^d_b)^2), kappa = g2^2 g3^2/(16 pi^2)^2,  Delta theta = Im tr(y^-1 c); same for d with u <-> d.
     f_ab constant gives a REAL trace, so only its mass dependence counts.  Shapes: M_a^2/(M_a^2+M_b^2), its log version, and random O(1) (the paper's upper-bound logic).
     Masses are sqrt(M^2 + |x|^2 v'^2).  d_n = 1.5e-16 theta e cm (2109.01630).
 (4) rivals: does supersymmetry at the quartic zero unify?  thermal leptogenesis at v' = 9e10."""
import json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
G = {"__file__": os.path.join(ROOT, "analysis", "toe_pass12978_sites.py"), "__name__": "x"}; exec(open(G["__file__"], encoding="utf-8").read().split("def every")[0], G); core = G["core"]
T = np.array([1 / 290, 1 / 600, 1 / 50, 1 / 20, .225, .042, .0037, .5, .0065]); tol = np.array([.5] * 7 + [.2, .5]); rng = np.random.default_rng(12)
def obs(Yu, Yd):
    Uu, su, _ = np.linalg.svd(Yu); Ud, sd, _ = np.linalg.svd(Yd); V = np.einsum("nji,njk->nik", Uu.conj(), Ud); A = np.abs(V)
    return np.stack([su[:, 1] / su[:, 0], su[:, 2] / su[:, 1], sd[:, 1] / sd[:, 0], sd[:, 2] / sd[:, 1], A[:, 2, 1], A[:, 1, 0], A[:, 2, 0], su[:, 0], sd[:, 0]], -1), V
dev = lambda o: np.max(np.abs(np.log10(np.maximum(o, 1e-30) / T)) / tol, axis=-1)            # <= 1 is accepted
C = lambda n: np.exp(rng.normal(0, .5, (n, 3, 3))) * np.exp(1j * rng.uniform(0, 2 * np.pi, (n, 3, 3))); P10 = lambda a: 10. ** a
st = lambda a: P10(np.stack([a[:, 0] + a[:, 1], a[:, 1], 0 * a[:, 0]], 1)); sg = lambda n: rng.choice([-1., 1.], (n, 3))
def m_null(h): n = len(h); Q = st(h[:, :2])[:, :, None]; return C(n) * Q * st(h[:, 2:4])[:, None, :] * P10(h[:, 4])[:, None, None], C(n) * Q * st(h[:, 5:7])[:, None, :] * P10(h[:, 7])[:, None, None]
def m_par(h): n = len(h); q = st(h[:, :2])[:, :, None]; return C(n) * q * P10(h[:, 8:11])[:, None, :], C(n) * q * P10(h[:, 11:14])[:, None, :], P10(h[:, 2:5]) * sg(n), P10(h[:, 5:8]) * sg(n)
def m_tied(h): return m_par(np.concatenate([h, np.zeros((len(h), 6))], 1))
def estimate(mod, lo, hi, label, N=1200000, seed=None):
    """marginal P = E_prior[accepted]; proposal = 0.15 prior + 0.85 Gaussian mixture adapted on tempered windows"""
    k = len(lo); vol = np.prod(hi - lo); mu = L_ = None; B = 40000; run = lambda h: (lambda m: obs(*(m if len(m) == 2 else core(*m))))(mod(h)); inside = lambda h: np.all((h >= lo) & (h <= hi), 1)
    def draw(n):
        h = rng.uniform(lo, hi, (n, k))
        if mu is not None: i = rng.random(n) < .8; h = np.where(i[:, None], mu[rng.integers(len(mu), size=n)] + rng.normal(size=(n, k)) @ L_.T, h)
        return h
    def q(h):
        u = inside(h) / vol
        if mu is None: return u
        Li = np.linalg.inv(L_); a_, b_ = h @ Li.T, mu @ Li.T; d = np.zeros(len(h))
        for i in range(0, len(h), 4000): e2 = (a_[i:i + 4000] ** 2).sum(1)[:, None] + (b_ ** 2).sum(1)[None] - 2 * a_[i:i + 4000] @ b_.T; d[i:i + 4000] = np.exp(-.5 * e2).mean(1)
        return .2 * u + .8 * d / abs(np.linalg.det(L_)) / (2 * math.pi) ** (k / 2)
    cut = 99.; it = 0
    if seed is not None: L_ = np.eye(k) * .45; mu = np.clip(np.array(seed) + rng.normal(size=(400, k)) * .3, lo, hi)
    while (cut > 1 or it < 8)and it < 45:                                             # sequential tempering of the windows
        h = draw(B); h = h[inside(h)]; e = dev(run(h)[0]); cut = max(1., np.sort(e)[250]); z = np.where(e <= cut)[0]; w = 1 / vol / q(h[z]); w /= w.sum(); it += 1
        S_ = np.cov(h[z].T, aweights=w) + 1e-4 * np.eye(k); ne = 1 / (w ** 2).sum(); L_ = np.linalg.cholesky(S_ * max(.15, ne ** (-2 / (k + 4)))); mu = h[rng.choice(z, 400, p=w)]
    s1 = s2 = 0.; n = 0; H, W = [], []
    for _ in range(N // B):
        h = draw(B); n += B; h = h[inside(h)]; a = dev(run(h)[0]) <= 1; w = 1 / vol / q(h[a]); s1 += w.sum(); s2 += (w ** 2).sum(); H.append(h[a]); W.append(w)
    P_, er = s1 / n, math.sqrt(s2) / n; print(f"(1) {label}: P = {P_:.2e} +- {er:.0e} ({sum(map(len, W))} accepted, effective {s1 ** 2 / max(s2, 1e-99):.0f}, {it} adaptation steps)", flush=True); return P_, er, np.concatenate(H), np.concatenate(W)
A_ = lambda *r: (np.array([x for (a, b), m in r for x in [a] * m], float), np.array([x for (a, b), m in r for x in [b] * m], float)); res["marginal"] = {}; out = {}
# seed: best region of Pass 12979 (all down-type partners light, M_d << x_d v'), rescaled so that y_b ~ 0.0065.  Order: q steps 2, M_u 3, M_d 3, columns x_u 3, columns x_d 3
SEED = [-.96, -1.45, .02, -.02, -.3, -3.5, -3.5, -3.5, -.4, -.3, -.1, -2.4, -2.2, -2.2]
runs = {"no parity, narrow": (m_null, A_(((-2, 0), 8)), None), "no parity, wide overall scales": (m_null, A_(((-2, 0), 4), ((-3.5, 0), 1), ((-2, 0), 2), ((-3.5, 0), 1)), None),
        "parity, masses only": (m_tied, A_(((-2, 0), 2), ((-2, 5), 6)), None), "parity, masses only, M/v' in 0.1..1e4": (m_tied, A_(((-2, 0), 2), ((-1, 4), 6)), None), "parity, masses + columns, wide": (m_par, A_(((-2, 0), 2), ((-4, 5), 6), ((-3.5, 0), 6)), SEED)}
for lab, (m, (lo, hi), sd0) in runs.items(): out[lab] = estimate(m, lo, hi, lab, seed=sd0); res["marginal"][lab] = dict(P=out[lab][0], err=out[lab][1], accepted=len(out[lab][2]))
n0 = "no parity, narrow"; assert abs(out[n0][0] / 5.38e-5 - 1) < .35, out[n0][0]; n0 = "no parity, wide overall scales"
bad = "parity, masses + columns, wide"; res["marginal"][bad] = dict(note="sampler explores one corner only (effective sample < 10 in 14 dimensions): P NOT usable; kept as a source of models for the EDM", plain_sampling="0 accepted in 3e7 draws (columns >= 1e-2, M/v' 1e-2..1e5): P < 1e-7 at 95%")
res["bayes_parity_vs_null"] = {k: out[k][0] / out[n0][0] for k in out if k.startswith('parity') and k != bad}; print("    Bayes factors parity / no parity:", {k: f"{v:.1e}" for k, v in res["bayes_parity_vs_null"].items()})
# models for the EDM: hyperparameters resampled by weight, coefficients redrawn, accepted ones kept
keep = []
for lab in [l for l in runs if l.startswith('parity') and len(out[l][2])]:
    _, _, H, W = out[lab]; h = H[rng.choice(len(H), 600000, p=W / W.sum())]; s = runs[lab][0](h); Yu, Yd = core(*s); o, V = obs(Yu, Yd); z = np.where(dev(o) <= 1)[0]; keep.append((lab,) + tuple(x[z] for x in s) + (Yu[z], Yd[z], V[z], z))
# ---- (2)
kap = .31 * .35 / (16 * math.pi ** 2) ** 2; LIM = 1.8e-26; r2 = np.random.default_rng(5); res["edm"] = {}
def dtheta(xu, xd, Mu, Md, shape):
    eu, ed = np.sqrt(Mu ** 2 + (np.abs(xu) ** 2).sum(1)), np.sqrt(Md ** 2 + (np.abs(xd) ** 2).sum(1)); out_ = 0
    for x, z, ea, eb, sa in ((xu, xd, eu, ed, np.sign(Mu)), (xd, xu, ed, eu, np.sign(Md))):
        a2, b2 = ea[:, :, None] ** 2, eb[:, None, :] ** 2; f = a2 / (a2 + b2) if shape == "M ratio" else r2.uniform(.3, 1, (len(x), 3, 3))
        y = np.einsum("nia,na,nja->nij", x, sa / ea, x.conj()); c = np.einsum("nia,nab,nka,nkb,njb->nij", x, f * (sa / ea)[:, :, None] / eb[:, None, :] ** 2, x.conj(), z, z.conj()); out_ = out_ + np.trace(np.linalg.solve(y, c), axis1=1, axis2=2).imag
    return kap * out_
for lab, xu, xd, Mu, Md, Yu, Yd, V, gid in keep:
    J = (V[:, 2, 1] * V[:, 1, 0] * V[:, 2, 0].conj() * V[:, 1, 1].conj()).imag; w = np.abs(J) / np.abs(V[:, 2, 1] * V[:, 1, 0] * V[:, 2, 0] * V[:, 1, 1]) > .8                  # observed sin(delta) ~ 0.92
    lightD = (np.abs(Md) < np.sqrt((np.abs(xd) ** 2).sum(1))).sum(1)[w]
    for sh in ("M ratio", "O(1) random"):
        d = 1.5e-16 * np.abs(dtheta(xu, xd, Mu, Md, sh))[w]; q = np.percentile(d, [5, 16, 50, 84, 95]); rec = dict(n=len(d), percentiles_5_16_50_84_95=q.tolist(), below_present_limit=float((d < LIM).mean()), visible_1em27_if_allowed=float((d[d < LIM] > 1e-27).mean()) if (d < LIM).any() else None, visible_1em28_if_allowed=float((d[d < LIM] > 1e-28).mean()) if (d < LIM).any() else None, median_number_of_light_D=float(np.median(lightD))); res["edm"][f"{lab} | {sh}"] = rec
        print(f"(2) {lab} | f = {sh}: n {len(d)}, light D partners {rec['median_number_of_light_D']:.0f}; |d_n| 5-16-50-84-95%: {['%.1e' % x for x in q]}; allowed today {rec['below_present_limit']:.2f}; of those above 1e-27: {rec['visible_1em27_if_allowed']}, above 1e-28: {rec['visible_1em28_if_allowed']}")
xu, xd, Mu, Md = keep[0][1:5]; ea = np.abs(Mu); y = np.einsum("nia,na,nja->nij", xu, 1 / Mu, xu.conj()); c = np.einsum("nia,na,nka,nkb,nb,njb->nij", xu, 1 / Mu, xu.conj(), xd, 1 / Md ** 2, xd.conj()); t = np.trace(np.linalg.solve(y, c), axis1=1, axis2=2); assert np.abs(t.imag / np.abs(t)).max() < 1e-6; print("    control: constant f gives a real trace (theta = 0): passed")
# ---- (4)
A = {"__name__": "x", "__file__": os.path.join(ROOT, "analysis", "toe_pass12976_threshold.py")}; exec(open(A["__file__"], encoding="utf-8").read().split("base = predict")[0], A); traj, OFF3 = A["traj"], A["OFF3"]; res["susy_unification"] = {}
for ms in (1e10, 5e10, 2.5e11):
    tt = math.log(ms / (172.6 - OFF3)); gY, g2, g3, *_ = traj(172.6, .118)(tt); p = np.array([3 / 5 / gY ** 2, 1 / g2 ** 2, 1 / g3 ** 2]) * 8 * math.pi ** 2; b = np.array([33 / 5, 1, -3]); L = (p[1] - p[2]) / (b[1] - b[2]) ; pU = p - b * L; res["susy_unification"][f"{ms:.0e}"] = dict(M_U=ms * math.exp(L), mismatch_2pi_over_alpha=float(pU[0] - pU[1]), percent=float((pU[0] - pU[1]) / pU[1] * 100)); print(f"(4) MSSM above {ms:.0e}: alpha_2 = alpha_3 at {ms * math.exp(L):.1e} GeV, alpha_1 misses by {pU[0] - pU[1]:+.1f} in 2 pi/alpha ({(pU[0] - pU[1]) / pU[1] * 100:+.1f}%)")
res["lepto"] = {}
for vp in (5e10, 9e10, 1e12):
    M2 = .05e-9 * (vp / 174) ** 2; eps = 3 * M2 * .05e-9 / (16 * math.pi * 174 ** 2); eta = .96e-2 * eps; res["lepto"][f"{vp:.0e}"] = dict(M2=M2, eps_max=eps, eta_max=eta, enhancement_needed=6.1e-10 / eta); print(f"    leptogenesis at v' = {vp:.0e}: M_2 ~ {M2:.1e} GeV, eta_B <= {eta:.1e}, needs enhancement x{6.1e-10 / eta:.0f} (efficiency 1)")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12982_lowenergy.json"), "w"), indent=1, default=float)
