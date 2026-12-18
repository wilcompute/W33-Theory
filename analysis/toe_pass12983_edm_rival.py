"""Pass 12983, parts 2, 3, 5.
 (C) neutron EDM of the parity-commuting family symmetry.  Loop function: scalar version of the W_R-gluon two-loop graph of 1803.08119 App. C,
       G(M_a, M_b) = int d^4k d^4l / [k^2 (k^2+M_a^2) (k^2+m_W'^2) l^2 (l+k)^2 ((l+k)^2+M_b^2)],   f_ab = M_a^2 M_b^2 G / (value at M_a = M_b = v').
     Numerators and colour factors are not included, so the overall O(1) factor is unknown; the mass dependence (which is what makes theta nonzero) is computed.
     Checks: f factorises for a partner much heavier than everything (theta contribution cancels); constant f gives theta = 0.
 (R) the supersymmetric rival (2609.28740) under the conventions used for Higgs Parity in Pass 12976.   (L) neutron EDM and LZ decision table."""
import itertools, json, math, os
import numpy as np
from scipy.interpolate import RegularGridInterpolator
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
src = open(os.path.join(ROOT, "analysis", "toe_pass12983_selection.py"), encoding="utf-8").read().split("out = {}; lc, hc")[0]; G = {"__file__": os.path.join(ROOT, "analysis", "x.py"), "__name__": "x"}
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(src, G)
core, obs, dev, m_vec, m_cont, m_mix, rng = (G[k] for k in ("core", "obs", "dev", "m_vec", "m_cont", "m_mix", "rng"))
# --- loop function
mW2 = .385 ** 2; lk = np.linspace(-14, 22, 361); k2 = np.exp(lk); ll = np.linspace(-18, 26, 881); l2 = np.exp(ll); lm = np.linspace(math.log(1e-3), math.log(1e7), 47)                     # lm = ln M, in units of v'
K2, L2 = np.meshgrid(k2, l2, indexing="ij"); J = []
for m in lm:
    M2 = math.exp(2 * m); A = L2 + K2 + M2; av = 2 / (A + np.sqrt(np.maximum(A * A - 4 * L2 * K2, 0))); J.append(np.trapezoid((1 / np.maximum(L2, K2) - av) * L2, ll, axis=1) / M2)
J = np.array(J); tab = np.array([[np.trapezoid(k2 * k2 / (k2 * (k2 + math.exp(2 * a)) * (k2 + mW2)) * J[j], lk) * math.exp(2 * a + 2 * lm[j]) for j in range(len(lm))] for a in lm])
fI = RegularGridInterpolator((lm, lm), np.log(tab), bounds_error=False, fill_value=None); f0 = float(np.exp(fI([[0., 0.]]))[0]); ftwo = lambda a, b: np.exp(fI(np.stack([np.log(a), np.log(b)], -1))) / f0
res["loop_function"] = {f"Ma={a:g}, Mb={b:g}": float(ftwo(np.array([a]), np.array([b]))[0]) for a in (.1, 1, 10, 1e3) for b in (.1, 1, 10, 1e3)}; print("(C) two-loop f_ab (v' units):", {k: round(v, 3) for k, v in res["loop_function"].items()})
kap = .31 * .35 / (16 * math.pi ** 2) ** 2; LIM = 1.8e-26
def theta(xu, xd, Mu, Md, shape):
    eu, ed = np.sqrt(Mu ** 2 + (np.abs(xu) ** 2).sum(1)), np.sqrt(Md ** 2 + (np.abs(xd) ** 2).sum(1)); t = []
    for x, z, ea, eb, sa in ((xu, xd, eu, ed, np.sign(Mu)), (xd, xu, ed, eu, np.sign(Md))):
        a, b = np.broadcast_arrays(ea[:, :, None], eb[:, None, :]); f = {"two-loop": lambda: ftwo(a, b), "M ratio": lambda: a ** 2 / (a ** 2 + b ** 2), "O(1) random": lambda: rng.uniform(.3, 1, a.shape), "constant": lambda: np.ones(a.shape)}[shape]()
        y = np.einsum("nia,na,nja->nij", x, sa / ea, x.conj()); c = np.einsum("nia,nab,nka,nkb,njb->nij", x, f * (sa / ea)[:, :, None] / eb[:, None, :] ** 2, x.conj(), z, z.conj()); t.append(np.trace(np.linalg.solve(y, c), axis1=1, axis2=2).imag)
    return kap * (t[0] + t[1])
Z = np.load(os.path.join(ROOT, "data", "toe_pass12983_models.npz")); res["edm"] = {}
for lab, mod, H in (("charges (3,2,0)", m_vec((3, 2, 0)), Z["H"]), ("(3,2,0), partner masses mixed", m_mix, Z["H"]), ("continuous charges", m_cont, Z["Hc"])):
    keep = []
    for rep in range(6):
        s = mod(H); Yu, Yd = core(*s); o, V = obs(Yu, Yd); JJ = np.abs((V[:, 2, 1] * V[:, 1, 0] * V[:, 2, 0].conj() * V[:, 1, 1].conj()).imag) / np.abs(V[:, 2, 1] * V[:, 1, 0] * V[:, 2, 0] * V[:, 1, 1]); z = (dev(o) <= 1) & (JJ > .8); keep.append([x[z] for x in s])
    s = [np.concatenate(x) for x in zip(*keep)]; assert np.abs(theta(*s, "constant")).max() < 1e-12
    for sh in ("two-loop", "M ratio", "O(1) random"):
        d = 1.5e-16 * np.abs(theta(*s, sh)); q = np.percentile(d, [5, 16, 50, 84, 95]); al = d < LIM; r = dict(n=len(d), percentiles=q.tolist(), allowed=float(al.mean()), above_1em27=float((d > 1e-27).mean()), above_1em28=float((d > 1e-28).mean())); res["edm"][f"{lab} | {sh}"] = r
        print(f"    {lab} | {sh}: n {len(d)}; |d_n| 5-16-50-84-95% {['%.1e' % x for x in q]}; allowed {al.mean():.2f}; > 1e-27: {r['above_1em27']:.2f}; > 1e-28: {r['above_1em28']:.2f}")
    if lab.startswith("charges"): eb = np.sort(np.sqrt(s[3] ** 2 + (np.abs(s[1]) ** 2).sum(1)), 1); eu = np.sort(np.sqrt(s[2] ** 2 + (np.abs(s[0]) ** 2).sum(1)), 1); res["partner_masses_in_vprime"] = dict(up=np.median(eu, 0).tolist(), down=np.median(eb, 0).tolist()); print("    median partner masses / v': up", np.median(eu, 0).round(2).tolist(), "down", np.median(eb, 0).round(1).tolist())
# --- (R) rival, conventions of Pass 12976: W = 15 GeV, reference 0.3 in Omega, trials 1/8
led = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json"), encoding="utf-8")); hp = json.load(open(os.path.join(ROOT, "data", "toe_pass12976_flavour_ledger.json")))["ledger"]; W = 15.; rg = np.random.default_rng(0)
Mt = rg.normal(172.60, .27, 400000); as_ = rg.normal(0, 1, 400000); lm0 = math.log10(4.86e10) - 1.57 * (Mt - 172.60) + .3 * .0009 / .0007 * as_                      # log10 mu0: slope 1.57/GeV (Pass 12976), alpha_s from the Buttazzo fit
p_open = float((lm0 > math.log10(7.8e10)).mean()); win = float(np.mean(np.clip(lm0 - math.log10(7.8e10), 0, None)) * .25); res["rival"] = dict(prob_scale_above_LZ_bound=p_open)
mt = W * .25 * 1.57; dm = .3 / .26 / (2 * 27 * math.log(1e19 / 1e-2))                     # 0.25 per decade for new scales, as for model A in toe_ledger.py
res["rival"].update(mt_factor=mt, mass_window=win, dark_matter_factor=dm, note="m_t: superpartner scale log-uniform over 4 decades (convention of model A); mass window: higgsino mass log-uniform over 4 decades must fall between 7.8e10 GeV and mu0; dark matter: Omega ~ exp(-2 m/T_RH), T_RH log-uniform")
ev = mt * win * dm / 8; res["rival"]["evidence"] = ev; res["rival"]["evidence_without_dark_matter_claim"] = mt / 8; res["rival"]["unification"] = "alpha_1 misses by 31-36 units of 2 pi/alpha: needs large thresholds or non-standard matching"
fl = json.load(open(os.path.join(ROOT, "data", "toe_pass12983_selection.json")))["bayes"]["commuting_continuous_vs_null"]; pen = float(fl); res["higgs_parity"] = dict(evidence_before_flavour=hp["evidence"], flavour_factor=pen, evidence_with_flavour=[x * pen for x in hp["evidence"]]); print("(R) rival: P(mu0 above the LZ bound) =", round(p_open, 2), "; factors m_t", round(mt, 2), "window", f"{win:.1e}", "DM", f"{dm:.1e}", "-> evidence", f"{ev:.1e}", "; without the dark-matter claim", round(mt / 8, 3)); print("    Higgs Parity:", hp["evidence"], "x flavour", round(pen, 3), "->", [f"{x:.1e}" for x in res["higgs_parity"]["evidence_with_flavour"]], "; A:", led["A"]["evidence"])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12983_edm_rival.json"), "w"), indent=1, default=float)
