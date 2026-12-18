"""Pass 12985, part 3: radiative theta from Banno-Hisano-Kitahara-Osamura, arXiv:2610.39697 (Oct 2026), eq. theta3, second and third terms (they dominate):
   theta = (16 pi^2)^-2 sum_abc { Im Tr(A_u^a A_u^b B_d^c) M_d^c [F_d^{ab;c}(0, mH') - F_d^{ab;c}(mH', 0)] + (u <-> d) },   A_q^a = x^a x^a^dagger,  B_q^a = x_q^{.a} (x_q^-1)^{a.}
 F is integrated in Euclidean space with exact 4D angular averages.  CONTROL: their benchmarks (m1/m3, m2/m3) = (10,3), (100,10): distributions peak at theta ~ 1e-5..1e-6 and one decade higher, kept fractions ~100% and ~20%.
 THEOREM: x_q = x_q0 * unitary (universal coupling, SO(3) at leading order) makes A^a, B^a multiples of the projector P_a on one column, P_a P_b = delta_ab P_a, so
   Im Tr(A_u^a A_u^b B_d^c) = Im Tr(A_u^a B_d^b) = Im Tr([A^1, A^2] A^3) = 0 identically: every invariant listed in that paper (Yukawa, gauge, Higgs-quartic) vanishes for any partner spectrum and any mixing."""
import io, contextlib, json, math, os
import numpy as np
from scipy.interpolate import RegularGridInterpolator
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = {}; rg = np.random.default_rng(2)
lp = np.linspace(-13, 34, 471); P = np.exp(lp); w = np.full(471, lp[1] - lp[0]); lm = np.linspace(math.log(3e-2), math.log(3e6), 28); Ms = np.exp(lm)
pp, qq = np.meshgrid(P, P, indexing="ij")
def kern(M):
    S = pp + qq + M * M; a1 = 2 / (S + np.sqrt(np.maximum(S * S - 4 * pp * qq, 0))); a0 = 1 / np.maximum(pp, qq); r = np.where(M * M > 1e-6 * (pp + qq), (a0 - a1) / (M * M), 0.); far = M * M <= 1e-6 * (pp + qq); r = np.where(far, 1 / np.maximum(np.abs(pp - qq) * np.maximum(pp, qq), M * M * np.maximum(pp, qq) * 1e-2 + 1e-300), r); r = np.where(far & (np.abs(pp - qq) < 1e-9 * pp), (a0 - a1) / (M * M), r)
    return a1 / (2 * qq) + ((qq - pp) / (2 * qq) + 1) * r
def table(mHp):
    wp = lambda m: np.array([w * P * P / ((P + M * M) * (P + m * m)) * M for M in Ms]); W0, W1 = wp(0.), wp(mHp); T = np.zeros((28,) * 3)
    for j, Mb in enumerate(Ms): K = kern(Mb); T[:, j, :] = (W0 @ K @ W1.T - W1 @ K @ W0.T) * Mb
    return T * Ms[None, None, :]                                                          # includes the extra factor M^c
tabs = {m: RegularGridInterpolator((lm,) * 3, table(m), bounds_error=False, fill_value=None) for m in (1., .3)}
def theta(xu, xd, Mu, Md, mHp=1., parts=False, gauge=0.):
    eu, ed = np.sqrt(Mu ** 2 + 0 * Mu), np.sqrt(Md ** 2); t = []
    for x, z, M, N_ in ((xu, xd, Mu, Md), (xd, xu, Md, Mu)):
        A = np.einsum("nia,nja->naij", x, x.conj()); zi = np.linalg.inv(z); B = np.einsum("nia,naj->naij", z, zi); s = 0.; lx, lz = (np.clip(np.log(np.abs(v)), lm[0], lm[-1]) for v in (M, N_))
        for a in range(3):
            for b in range(3):
                AB = A[:, a] @ A[:, b]
                for c in range(3): f = tabs[mHp](np.stack([lx[:, a], lx[:, b], lz[:, c]], 1)) * np.sign(M[:, a] * M[:, b]); s = s + np.einsum("nij,nji->n", AB, B[:, c]).imag * f
            if gauge:
                for c in range(3): s = s + gauge * np.einsum("nij,nji->n", A[:, a], B[:, c]).imag * tabs[mHp](np.stack([lx[:, a], lx[:, a], lz[:, c]], 1)) * np.sign(M[:, a] * N_[:, c])
        t.append(s / (16 * math.pi ** 2) ** 2)
    return t if parts else t[0] + t[1]
if __name__ == "__main__":
    def ckm(a, b, c, d):
        s1, s2, s3 = np.sin(a), np.sin(b), np.sin(c); c1, c2, c3 = np.cos(a), np.cos(b), np.cos(c); e = np.exp(1j * d)
        return np.moveaxis(np.array([[c1 * c3, s1 * c3, s3 / e], [-s1 * c2 - c1 * s2 * s3 * e, c1 * c2 - s1 * s2 * s3 * e, s2 * c3], [s1 * s2 - c1 * c2 * s3 * e, -c1 * s2 - s1 * c2 * s3 * e, c2 * c3]]), 2, 0)
    v = 174.1; mu, md = np.array([1.05e-3, .531, 143.]) / v, np.array([2.28e-3, .0451, 2.41]) / v; o1 = np.ones(1); Vc = ckm(math.asin(.22517) * o1, math.asin(.04189) * o1, .003763 * o1, 1.154 * o1)[0]; out["control"] = {}; n = 60000
    def Vp():
        a = rg.uniform(0, 2 * np.pi, (6, n)); ph = np.stack([np.exp(1j * (a[4] + a[5] / 3 ** .5)), np.exp(1j * (-a[4] + a[5] / 3 ** .5)), np.exp(-2j * a[5] / 3 ** .5)], 1); return ph[:, :, None] * ckm(*a[:4])
    for m1, m2 in ((10, 3), (100, 10)):
        MU, MD = np.array([m1, m2, 1.]), np.array([m1, m1, m2], float); xu = np.einsum("ij,j,njk,k->nik", Vc.conj().T, np.sqrt(mu), Vp(), np.sqrt(MU)); xd = np.einsum("i,nik,k->nik", np.sqrt(md), Vp(), np.sqrt(MD))
        ok = np.maximum(np.linalg.svd(xu, compute_uv=False)[:, 0], np.linalg.svd(xd, compute_uv=False)[:, 0]) < math.sqrt(4 * math.pi); t1, t2 = theta(xu[ok], xd[ok], np.tile(MU, (ok.sum(), 1)), np.tile(MD, (ok.sum(), 1)), parts=True)
        out["control"][f"({m1},{m2})"] = dict(kept=float(ok.mean()), log10_theta_uud=np.percentile(np.log10(np.abs(t1)), [16, 50, 84]).tolist(), log10_theta_ddu=np.percentile(np.log10(np.abs(t2)), [16, 50, 84]).tolist(), above_limit=float((np.abs(t1 + t2) > 1.2e-10).mean())); print("control", m1, m2, out["control"][f"({m1},{m2})"])
    # exact zero
    q = lambda: np.linalg.qr(rg.normal(size=(2000, 3, 3)) + 1j * rg.normal(size=(2000, 3, 3)))[0]; z = theta(.9 * q(), .4 * q(), 10 ** rg.uniform(0, 5, (2000, 3)), 10 ** rg.uniform(0, 5, (2000, 3)), gauge=.3); out["universal_coupling_max_theta"] = float(np.abs(z).max()); print("universal coupling: max |theta| =", out["universal_coupling_max_theta"])
    # earlier models
    G = {"__file__": os.path.join(ROOT, "analysis", "x.py"), "__name__": "x"}
    with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(ROOT, "analysis", "toe_pass12985_so3_breaking.py"), encoding="utf-8").read().split("lo = np.array([-1")[0].replace("os.path.abspath(__file__)", "os.path.join(%r, 'analysis', 'x.py')" % ROOT), G)
    core, obs, dev, mv = G["core"], G["obs"], G["dev"], G["G"]["m_vec"]; J = lambda V: np.abs((V[:, 2, 1] * V[:, 1, 0] * V[:, 2, 0].conj() * V[:, 1, 1].conj()).imag) / np.abs(V[:, 2, 1] * V[:, 1, 0] * V[:, 2, 0] * V[:, 1, 1]); D = os.path.join(ROOT, "data"); out["models"] = {}
    def rec(nm, t): d = 1.5e-16 * np.abs(t); out["models"][nm] = dict(n=len(d), dn=np.percentile(d, [5, 16, 50, 84, 95]).tolist(), allowed=float((d < 1.8e-26).mean()), above_1em27=float((d > 1e-27).mean()), above_1em28=float((d > 1e-28).mean())); print(nm, {k: (["%.1e" % x for x in u] if isinstance(u, list) else round(u, 3)) for k, u in out["models"][nm].items()})
    for nm, mod, f in (("Pass 12983, charges (3,2,0)", mv((3, 2, 0)), "toe_pass12983_models.npz"), ("Pass 12984, charges (1,0,-1)", mv((2, 1, 0)), "toe_pass12984_models.npz")):
        K = []
        for r in range(8): s = mod(np.load(os.path.join(D, f))["H"].astype(float)); o, V = obs(*core(*s)); zz = (dev(o) <= 1) & (J(V) > .8); K.append([x[zz] for x in s])
        s = [np.concatenate(x) for x in zip(*K)]; rec(nm, theta(*s, gauge=.3)); rec(nm + ", m_H' = 0.3 v'", theta(*s, mHp=.3, gauge=.3))
    # SO(3) model with symmetry-breaking corrections to the universal coupling
    C, osc, xo, herm, sz = (G[k] for k in ("C", "osc", "xo", "herm", "sz")); H = np.load(os.path.join(D, "toe_pass12985_S.npz"))["H"].astype(float); keep = []
    for r in range(40):
        h = H[rg.integers(len(H), size=40000)]; n = len(h); F = C(n); cu, cd = sz(h[:, :3]) * osc(n), sz(h[:, 3:6]) * osc(n); xu, xd = xo(n), xo(n); s = G["finish"](herm(F, cu), herm(F, cd), xu, xd); o, V = obs(*core(*s)); zz = (dev(o) <= 1) & (J(V) > .5); keep.append([a[zz] for a in (F, cu, cd, xu, xd)])
    F, cu, cd, xu, xd = (np.concatenate(a) for a in zip(*keep)); N = len(F); E = np.eye(3)[None]
    def build(kappa):
        q = []
        for M, x in ((cu, xu), (cd, xd)): tt = np.abs(cd) / np.abs(cd)[:, :1] * osc(N); fr = herm(F, tt); fr = fr / np.linalg.norm(fr, axis=(1, 2))[:, None, None]; wv, W = np.linalg.eigh(herm(F, M)); k = np.argsort(-np.abs(wv), 1); W = np.take_along_axis(W, k[:, None, :], 2); q.append((x[:, None, None] * (E + kappa * fr) @ W, np.take_along_axis(wv, k, 1)))
        return q[0][0], q[1][0], q[0][1], q[1][1]
    med = {}
    for kappa in (0., 1e-5, 1e-4, 1e-3, 1e-2, .1, .3): t = theta(*build(kappa), gauge=.3); rec(f"SO(3) universal coupling, correction kappa = {kappa:g}", t); med[kappa] = float(np.median(1.5e-16 * np.abs(t)))
    json.dump(out, open(os.path.join(D, "toe_pass12985_theta.json"), "w"), indent=1, default=float)
