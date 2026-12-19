"""Pass 12987.
 (A) POWER SUPPRESSION.  Below the second partner the only flavour objects are one vector u (the light partner's coupling, A = |u><u|) and hermitian matrices C linear in 1/M.  Then every correction has the form
     Y = alpha C + beta A C + gamma C A + delta A C A with real coefficients, and det Y is real (A C A = <u|C|u> A; matrix determinant lemma).  Above v' parity is exact up to v'^2/M^2.
     So theta = O(v'^2/M_2^2) to all loop orders.  Tested on the two-loop integral of arXiv:2610.39697: parity-odd loop functions must lose their dependence on a heavy partner mass like 1/M^2.
 (B) SPHERE.  Fermion zero modes with flux 3: v(z) = (1, sqrt2 z, z^2)/(1+|z|^2), an SO(3) vector, NULL: v.v = 0.  Point masses X X at y_A give M = sum m_A v_A v_A^T exactly: rank one each, no universal term.
     An SO(3)-invariant kernel K maps v v^T to lambda v v^T, so propagation does not change this (Schur: flux-6 sections contain spin 2 of lowest weight only for ... checked numerically).
 (C) quark fit with three points, (D) neutrinos from two other points, (E) running of x_u from the gauge coupling."""
import io, contextlib, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = {}; D = os.path.join(ROOT, "data"); rg = np.random.default_rng(8)
def load(fn, cut):
    G = {"__file__": os.path.join(ROOT, "analysis", "x.py"), "__name__": "x"}
    with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(ROOT, "analysis", fn), encoding="utf-8").read().split(cut)[0], G)
    return G
# ---- (A)
w = 0
for _ in range(2000):
    C = rg.normal(size=(3, 3)) + 1j * rg.normal(size=(3, 3)); C = C + C.conj().T; u = rg.normal(size=3) + 1j * rg.normal(size=3); A = np.outer(u, u.conj()); c = rg.normal(size=4); d = np.linalg.det(c[0] * C + c[1] * A @ C + c[2] * C @ A + c[3] * A @ C @ A); w = max(w, abs(d.imag) / abs(d))
out["one_vector_max_im_det"] = w
A2 = lambda: (lambda p: np.outer(p, p.conj()))(rg.normal(size=3) + 1j * rg.normal(size=3)); C = np.diag([1., 2, 5]).astype(complex); a, b = A2(), A2(); d = np.linalg.det(C + .3 * a @ C @ b); out["two_vectors_im_det_control"] = abs(d.imag / d); print("(A) one light vector: max |Im det/det| =", f"{w:.1e}", "; control with two vectors:", round(out["two_vectors_im_det_control"], 3))
T = load("toe_pass12985_theta.py", 'if __name__ == "__main__"'); f = lambda a, b, c: float(T["tabs"][1.](np.log([[a, b, c]]))[0]); grid = [3., 10., 30., 100., 300., 1000., 1e4]
out["loop_function"] = dict(M=grid, light_a=[f(1, 1, m) for m in grid], heavy_b=[f(1, m, 30) for m in grid]); fc = np.array(out["loop_function"]["light_a"]); print("    parity-odd loop function F(U3, U3; D) against M_D:", np.round(fc, 4).tolist())
s = np.diff(np.log(np.abs(np.diff(fc)))) / np.diff(np.log(np.sqrt(np.array(grid[:-1]) * np.array(grid[1:])))); out["loop_function"]["slope_of_mass_dependence"] = s.tolist(); print("    logarithmic slope of its M_D dependence:", np.round(s, 2).tolist(), "; F(U3, M; 30):", ["%.2e" % x for x in out["loop_function"]["heavy_b"]])
# three-loop structure with the correct decoupling: antisymmetric function of two partner masses, power suppressed in the heavier one
H = np.load(os.path.join(D, "toe_pass12985_S.npz"))["H"].astype(float); G = load("toe_pass12985_so3_breaking.py", "lo = np.array([-1"); est, obs, core, dev, Cr, osc, xo, herm, sz, finish, null = (G[k] for k in ("est", "obs", "core", "dev", "C", "osc", "xo", "herm", "sz", "finish", "null")); rng = G["rng"]; P10 = lambda q: 10. ** q; K = []
Jl = lambda V: np.abs((V[:, 2, 1] * V[:, 1, 0] * V[:, 2, 0].conj() * V[:, 1, 1].conj()).imag) / np.abs(V[:, 2, 1] * V[:, 1, 0] * V[:, 2, 0] * V[:, 1, 1])
for r in range(25):
    h = H[rng.integers(len(H), size=40000)]; n = len(h); F = Cr(n); z = [xo(n), xo(n)]; s_ = finish(herm(F, sz(h[:, :3]) * osc(n)), herm(F, sz(h[:, 3:6]) * osc(n)), *z); o, V = obs(*core(*s_)); ok = (dev(o) <= 1) & (Jl(V) > .5); K.append([q[ok] for q in (s_[0] / z[0][:, None, None], s_[1] / z[1][:, None, None], s_[2], s_[3], z[0])])
Wu, Wd, Mu, Md, xu = (np.concatenate(q) for q in zip(*K)); V = np.einsum("nia,nib->nab", Wu.conj(), Wd); pre = 4 * math.pi / 30 * 4 / 3 / (16 * math.pi ** 2) ** 3
def nxt(M, U, Mp):
    l = np.log1p(Mp ** 2); r = 1 / (1 + Mp ** 2); g = (l[:, :, None] - l[:, None, :]) * np.sqrt(0) if False else (l[:, :, None] - l[:, None, :]) * np.minimum(r[:, :, None], r[:, None, :]) ; t = np.einsum("na,nb,nac,nbc,nbd,nad,ncd->n", M, 1 / M, U.conj(), U, U.conj(), U, g); return t.imag
td = pre * xu ** 4 * nxt(Md, V.conj().transpose(0, 2, 1), Mu); tu = pre * nxt(Mu, V, Md); out["next_order_with_decoupling"] = {f"x_d={x}": dict(dn=np.percentile(1.5e-16 * np.abs(td + x ** 4 * tu), [16, 50, 84]).tolist(), allowed=float((np.abs(td + x ** 4 * tu) < 1.2e-10).mean())) for x in (1., .3)}; out["second_partner_over_vprime"] = dict(up=float(np.median(np.sort(np.abs(Mu), 1)[:, 1])), down=float(np.median(np.sort(np.abs(Md), 1)[:, 1]))); print("    neutron EDM at the next order with decoupling:", out["next_order_with_decoupling"], "; second partners at", out["second_partner_over_vprime"])
# ---- (B)
v = lambda z: np.array([1, math.sqrt(2) * z, z * z]) / (1 + abs(z) ** 2); eps = np.array([[0, 0, 1], [0, -1, 0], [1, 0, 0.]])                     # SO(3)-invariant metric in the m = 0, 1, 2 basis
zs = rg.normal(size=200) + 1j * rg.normal(size=200); out["null_vector_max"] = float(max(abs(v(z) @ eps @ v(z)) for z in zs))
th, wt = np.polynomial.legendre.leggauss(40); ph = np.arange(80) * 2 * math.pi / 80; Gm = np.zeros((3, 3), complex); Zm = lambda c, p: math.sqrt((1 - c) / (1 + c)) * np.exp(1j * p)
for c, w_ in zip(th, wt):
    for p in ph: q = v(Zm(c, p)); Gm += w_ * (2 * math.pi / 80) * np.outer(q, q.conj())
out["zero_mode_gram"] = np.round(np.diag(Gm).real / (4 * math.pi), 6).tolist(); assert np.abs(Gm - np.diag(np.diag(Gm))).max() < 1e-10 and np.ptp(np.diag(Gm).real) < 1e-9
# isotropic propagation of the charge-2q bilinear: K(y, y0) = k(|<y|y0>|) * (phase)^6-section <v(y)|v(y0)>-type kernel; result must be proportional to v0 v0^T
z0 = .6 - .3j; S0 = np.outer(v(z0), v(z0)); acc = np.zeros((3, 3), complex); spn = lambda z: np.array([1, z]) / math.sqrt(1 + abs(z) ** 2)
for c, w_ in zip(th, wt):
    for p in ph: zz = Zm(c, p); ov = np.vdot(spn(zz), spn(z0)); acc += w_ * (2 * math.pi / 80) * np.outer(v(zz), v(zz)) * ov ** 4 * math.exp(-3 * (1 - abs(ov) ** 2))
lam = np.vdot(S0, acc) / np.vdot(S0, S0); out["propagation_preserves_rank_one"] = float(np.abs(acc - lam * S0).max() / abs(lam)); print("(B) v.v =", out["null_vector_max"], "; modes orthonormal", out["zero_mode_gram"], "; propagated point mass differs from a point mass by", out["propagation_preserves_rank_one"])
# ---- (C) points on a mirror circle (parity): real vectors w(alpha) = (cos, sin, 1)/sqrt2; masses sizes as before
cone = lambda al: np.stack([np.cos(al), np.sin(al), np.ones_like(al)], 1) / math.sqrt(2)                                                            # (n, 3 components, 3 points)
def circ(h, adj=False, general=False):
    n = len(h); sgn = lambda: rng.choice([-1., 1.], (n, 3)) if True else 1
    if general: z = np.tan(np.arccos(rng.uniform(-1, 1, (n, 3))) / 2) * np.exp(2j * np.pi * rng.random((n, 3))); W = np.stack([np.ones_like(z), math.sqrt(2) * z, z * z], 1) / (1 + np.abs(z) ** 2)[:, None, :]
    else: W = cone(rng.uniform(0, 2 * np.pi, (n, 3))).astype(complex)
    o = []
    for k, a in enumerate((h[:, :3], h[:, 3:6])):
        M = np.einsum("nia,na,nja->nij", W, sz(a) * sgn() * np.exp(rng.normal(0, .1, (n, 3))), W.conj())
        if adj: b = rng.normal(size=(n, 3)); b /= np.linalg.norm(b, axis=1)[:, None]; E = np.zeros((n, 3, 3)); E[:, 0, 1], E[:, 1, 2], E[:, 2, 0] = b[:, 2], b[:, 0], b[:, 1]; E = E - E.transpose(0, 2, 1); M = M + 1j * (P10(h[:, 6 + k]) * sz(a)[:, 0])[:, None, None] * E
        o.append(M)
    return finish(o[0], o[1], xo(n), xo(n))
lo = np.array([-1, 0, 0, -1, 0, 0], float); hi = np.array([2.5, 4, 4, 2.5, 4, 4], float); SV = [.1, 2.4, 2.8, 2., 1.7, 1.3]; out["points"] = {}
for nm, m, l, u_, sd in (("three points on a mirror circle", lambda h: circ(h), lo, hi, SV), ("same + adjoint term for CP", lambda h: circ(h, adj=True), np.r_[lo, [-6, -6]], np.r_[hi, [0, 0]], SV + [-5, -3]), ("three points anywhere, hermitian", lambda h: circ(h, general=True), lo, hi, SV)):
    r = est(m, l, u_, nm, N=600000, seed=sd); rec = dict(P=r[0], err=r[1], relative_to_null=r[0] / null)
    if len(r[2]):
        h = r[2][rng.choice(len(r[2]), 200000, p=r[3] / r[3].sum())]; Yu, Yd = core(*m(h)); o, V_ = obs(Yu, Yd); ok = dev(o) <= 1; o, V_ = o[ok], V_[ok]; rec.update(models=int(ok.sum()), sin_delta=np.percentile(Jl(V_), [16, 50, 84]).tolist(), Vus=np.percentile(o[:, 4], [16, 50, 84]).tolist(), ratio=np.percentile(o[:, 6] / (o[:, 4] * o[:, 5]), [16, 50, 84]).tolist())
    out["points"][nm] = rec; print("(C)", nm, {k: (np.round(q, 3).tolist() if isinstance(q, list) else q) for k, q in rec.items()}, flush=True)
# ---- (E) x_u from the 6D gauge coupling: sqrt2 g psi^dagger T^a lambda^a phi, root generator element 1/sqrt2, identical zero-mode profiles -> x_u(M_G) = g_G
a3i, ai = 25., 25.; res = []
for agi in (22., 25., 28.):
    g = np.full(4, math.sqrt(4 * math.pi / agi)); x = g[0]; b = np.array([-7 + 2 / 3 * 8, -3 + 2 / 3 * 8, -3 + 2 / 3 * 8, 4.5 + 2 / 3 * 8]); t = 0; LG = math.log(6e16 / 9e10)
    for i in range(4000):
        mu = LG - t; nU = 1 + (mu > math.log(494)) + (mu > math.log(1.45e5)); b_ = np.array([-7 + 16 / 3 * nU, -3 + 16 / 3 * nU, -3 + 16 / 3 * nU, 4.5 + 16 / 3 * nU]); dt = LG / 4000; gs = 8 * g[0] ** 2 + 9 / 4 * g[1] ** 2 + 3 * (3 / 8) * ((1 / 3) ** 2 + (4 / 3) ** 2) * g[3] ** 2
        x -= dt * x / (16 * math.pi ** 2) * ((1.5 + 3 * nU + 2) * x * x - gs) ; g = g - dt * b_ * g ** 3 / (16 * math.pi ** 2); t += dt
    res.append(dict(inverse_alpha_G=agi, x_at_MG=math.sqrt(4 * math.pi / agi), x_at_vprime=float(x)))
out["gauge_yukawa"] = res; print("(E) x_u:", res)
json.dump(out, open(os.path.join(D, "toe_pass12987_sphere.json"), "w"), indent=1, default=float)
