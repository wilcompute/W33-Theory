"""Pass 12984, part 2.
 (A) theta from the published leading three-loop structure, Hisano et al. 2301.13405 eq. (4.2): theta = (16 pi^2)^-2 (v'/Mtilde)^2 Im Tr(A_d^a [A_u^b, A_u^c]) f^{bc}, A_q^a = x_q^a x_q^a^dagger,
     Mtilde = heaviest quark in the loop, f antisymmetric and O(1).  CONTROL: their benchmark (universal M_d, M_u = (1,1,1e-3) and (1,1,1e-2)), fraction above the limit 42.1% / 32.2% for max x < 4 pi.
     This is the same loop order as the W_R-gluon estimate of Passes 12982-83 (two loops in the mass matrix = three in theta).
 (B) is the mass hierarchy explainable by a symmetry that commutes with P?  (C) gauge coupling at unification with three 45 + 10 partner families.  (D) K -> pi a if U(1)_F is global."""
import io, contextlib, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}; rng = np.random.default_rng(7)
src = open(os.path.join(ROOT, "analysis", "toe_pass12983_edm_rival.py"), encoding="utf-8").read().split("# --- (R) rival")[0].split("Z = np.load(")[0]; G = {"__file__": os.path.join(ROOT, "analysis", "x.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()): exec(src, G)
core, obs, dev, m_vec, theta2 = (G[k] for k in ("core", "obs", "dev", "m_vec", "theta")); LIM = 1.8e-26; TH = LIM / 1.5e-16
def th3(xu, xd, Mu, Md, f="step"):
    """sum over a, b < c; M includes the v' contribution; f = +-1 ('step') or (Mb^2-Mc^2)/(Mb^2+Mc^2) ('smooth'); also the u <-> d structure"""
    eu, ed = np.sqrt(Mu ** 2 + (np.abs(xu) ** 2).sum(1)), np.sqrt(Md ** 2 + (np.abs(xd) ** 2).sum(1)); t = 0
    for x, z, ex, ez in ((xu, xd, eu, ed), (xd, xu, ed, eu)):
        Ab = np.einsum("nia,nja->naij", x, x.conj()); Az = np.einsum("nia,nja->naij", z, z.conj())
        for b in range(3):
            for c in range(b + 1, 3):
                co = Ab[:, b] @ Ab[:, c] - Ab[:, c] @ Ab[:, b]; r = (ex[:, b] ** 2 - ex[:, c] ** 2) / (ex[:, b] ** 2 + ex[:, c] ** 2); r = np.sign(r) if f == "step" else r
                for a in range(3): t = t + np.einsum("nij,nji->n", Az[:, a], co).imag * r / np.maximum(np.maximum(ex[:, b], ex[:, c]), ez[:, a]) ** 2
    return t / (16 * math.pi ** 2) ** 2
# control: reproduce their benchmark
def ckm(a, b, c, d):
    s1, s2, s3 = np.sin(a), np.sin(b), np.sin(c); c1, c2, c3 = np.cos(a), np.cos(b), np.cos(c); e = np.exp(1j * d)
    return np.moveaxis(np.array([[c1 * c3, s1 * c3, s3 / e], [-s1 * c2 - c1 * s2 * s3 * e, c1 * c2 - s1 * s2 * s3 * e, s2 * c3], [s1 * s2 - c1 * c2 * s3 * e, -c1 * s2 - s1 * c2 * s3 * e, c2 * c3]]), 2, 0)
n = 200000; v = 174.1; mu = np.array([1.2e-3, .528, 143.]) / v; md = np.array([2.4e-3, .0454, 2.41]) / v; one = np.ones(1); Vc = ckm(.2265 * one, .0405 * one, .0037 * one, 1.14 * one)[0]; res["control"] = {}
for r, pub in ((1e-3, .421), (1e-2, .322)):
    M = np.array([1 / r, 1 / r, 1.]); a = rng.uniform(0, 2 * np.pi, (6, n)); U = ckm(*a[:4]); ph = np.stack([np.exp(1j * a[4]), np.exp(1j * a[5]), np.exp(-1j * (a[4] + a[5]))], 1)
    xu = np.einsum("ij,nj,nja->nia", Vc.conj().T, np.sqrt(mu) * ph, U) * np.sqrt(M); xd = np.diag(np.sqrt(md / r)).astype(complex); co = np.einsum("nia,nja->naij", xu, xu.conj()); Ad = xd @ xd.conj().T
    t = np.abs(np.einsum("ij,nji->n", Ad, co[:, 0] @ co[:, 2] - co[:, 2] @ co[:, 0]).imag) * r ** 2 / (16 * math.pi ** 2) ** 2; ok = np.linalg.svd(xu, compute_uv=False)[:, 0] < 4 * math.pi
    for nm, tl in (("published theta limit", 1.1e-10),): fr = float(((t > tl) & ok).mean()); res["control"][f"M3/M1={r:g}"] = dict(ours=fr, ours_relative_to_kept=float((t[ok] > tl).mean()), published=pub, kept=float(ok.mean())); print("(A) control", r, res["control"][f"M3/M1={r:g}"])
keep = {}; res["edm"] = {}
for lab, mod, H in (("(1,0,-1), intact SO(10)", m_vec((2, 1, 0)), np.load(os.path.join(ROOT, "data", "toe_pass12984_models.npz"))["H"].astype(float)), ("(3,2,0) of Pass 12983", m_vec((3, 2, 0)), np.load(os.path.join(ROOT, "data", "toe_pass12983_models.npz"))["H"].astype(float))):
    K = []
    for rep in range(8):
        s = mod(H); o, V = obs(*core(*s)); Jn = np.abs((V[:, 2, 1] * V[:, 1, 0] * V[:, 2, 0].conj() * V[:, 1, 1].conj()).imag) / np.abs(V[:, 2, 1] * V[:, 1, 0] * V[:, 2, 0] * V[:, 1, 1]); z = (dev(o) <= 1) & (Jn > .8); K.append([x[z] for x in s])
    s = [np.concatenate(x) for x in zip(*K)]; keep[lab] = s
    for nm, t in (("published three-loop structure, f = +-1", th3(*s)), ("same, smooth f", th3(*s, "smooth")), ("W_R-gluon estimate of Pass 12983", theta2(*s, "two-loop"))):
        d = 1.5e-16 * np.abs(t); q = np.percentile(d, [5, 16, 50, 84, 95]); res["edm"][f"{lab} | {nm}"] = dict(n=len(d), percentiles=q.tolist(), allowed=float((d < LIM).mean()), above_1em27=float((d > 1e-27).mean()), above_1em28=float((d > 1e-28).mean())); print("   ", lab, "|", nm, {k: (["%.1e" % x for x in u] if isinstance(u, list) else round(u, 3)) for k, u in res["edm"][f"{lab} | {nm}"].items()})
# (B) theorem check: any abelian P-commuting symmetry leaves Q_i Q^c_sigma(i) neutral; the allowed O(3) invariants at zeroth order give equal masses.  What the fits need:
xu, xd, Mu, Md = keep["(1,0,-1), intact SO(10)"]; eu = np.sort(np.sqrt(Mu ** 2 + (np.abs(xu) ** 2).sum(1)), 1); ed = np.sort(np.sqrt(Md ** 2 + (np.abs(xd) ** 2).sum(1)), 1); res["partner_masses"] = dict(up=np.median(eu, 0).tolist(), down=np.median(ed, 0).tolist()); print("(B) median partner masses / v': up", np.median(eu, 0).round(1).tolist(), "down", np.median(ed, 0).round(1).tolist())
# (C) unified coupling: three 45 (U partners) and three 10 (D partners), Weyl fermions; b += 2/3 T: T(45) = 8, T(10) = 1
vp = 9e10; MG = 1.0e16; a0 = 1 / 41.; L = lambda m: np.clip(np.log(MG / (m * vp)), 0, None); shift = (2 / 3 * 8 * L(eu).sum(1) + 2 / 3 * 2 * L(ed).sum(1)) / (2 * math.pi); ai = 1 / a0 - shift
res["unified_coupling"] = dict(inverse_alpha_percentiles=np.percentile(ai, [5, 50, 95]).tolist(), perturbative_fraction=float((ai > 1).mean()), note="M_G = 1e16 GeV and 1/alpha_G = 41 without partners are inputs (Pass 12976 range), D partners as Dirac (3 + 3bar + doublets) = 10 of SO(10) with T = 1 counted twice for safety"); print("(C) 1/alpha_G with partners:", res["unified_coupling"]["inverse_alpha_percentiles"], "perturbative", res["unified_coupling"]["perturbative_fraction"])
# (D) familon: g_sd = |(V_d^dagger T V_d)_sd|, T = diag(1,0,-1)
Yd = core(xu, xd, Mu, Md)[1]; U, sv, _ = np.linalg.svd(Yd); g = np.abs(np.einsum("nia,i,nib->nab", U.conj(), np.array([1., 0, -1]), U)); res["familon"] = dict(g_sd=np.percentile(g[:, 1, 2], [16, 50, 84]).tolist(), g_bs=np.percentile(g[:, 0, 1], [16, 50, 84]).tolist(), g_bd=np.percentile(g[:, 0, 2], [16, 50, 84]).tolist())
mK, mp, tau, hb = .493677, .13957, 1.238e-8, 6.582e-25; br = lambda F: (mK ** 3 / (16 * math.pi * F ** 2)) * (1 - (mp / mK) ** 2) ** 3 * tau / hb                # F = f / g_sd, L = (d a/F) sbar gamma d, f+(0) ~ 1
res["familon"]["F_at_BR_1e-11"] = math.sqrt(br(1.) / 1e-11); res["familon"]["BR_at_F_1e12"] = br(1e12); print("(D) familon couplings g_sd, g_bs, g_bd:", res["familon"])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12984_edm_tests.json"), "w"), indent=1, default=float)
