"""Pass 12985, part 2: stress tests of the universal-coupling model.
 (a) the SO(3)-invariant universal partner mass m0 is allowed by every P-commuting symmetry: model U = S + m0 of the size of the smallest flavon mass.  Two flavons + m0 is excluded analytically: the
     direction orthogonal to both is a common eigenvector, so V_cb = V_ub = 0.
 (b) fixed power p = 2 (up-type sizes are the squares of the down-type ones)
 (c) corrections x -> x (1 + kappa sum_A t_A phi_A phi_A^dagger): neutron EDM
 (d) leptons on the SAME flavon directions as the accepted quark models; rank-3 and rank-2 neutrino matrices
 (e) charged leptons against down quarks at M_G; (f) two-loop test of the M_t prediction with complete partner multiplets; (g) dark matter and leptogenesis numbers"""
import io, contextlib, itertools, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = {}
s0 = open(os.path.join(ROOT, "analysis", "toe_pass12985_so3_breaking.py"), encoding="utf-8").read(); exec(s0.split("lo = np.array([-1")[0].replace("__file__", "__FILE__") if False else s0.split("lo = np.array([-1")[0])
t = open(os.path.join(ROOT, "analysis", "toe_pass12984_edm_tests.py"), encoding="utf-8").read(); exec("def th3(" + t.split("def th3(")[1].split("# control")[0]); g2 = {"__file__": os.path.join(ROOT, "analysis", "x.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(ROOT, "analysis", "toe_pass12983_edm_rival.py"), encoding="utf-8").read().split("Z = np.load(")[0], g2)
rg = np.random.default_rng(9); E3 = np.eye(3)[None]; lo = np.array([-1, 0, 0, -1, 0, 0], float); hi = np.array([2.5, 4, 4, 2.5, 4, 4], float); SV = [.1, 2.4, 2.8, 2., 1.7, 1.3]
def U(h):
    n = len(h); F = C(n); o = [herm(F, sz(a) * osc(n)) + (P10(a[:, 0]) * osc(n)[:, 0])[:, None, None] * E3 for a in (h[:, :3], h[:, 3:6])]; return finish(o[0], o[1], xo(n), xo(n))
def P2(h): return Pm(np.concatenate([h, np.full((len(h), 1), 2.)], 1))
for k, (m, l, u, sd, lab) in dict(U=(U, lo, hi, SV, "shared directions + universal mass"), P2=(P2, np.array([-1, 0, 0, -1.]), np.array([2.5, 4, 4, 2.5]), [2., 1.5, 1.2, .1], "shared, up = down^2")).items(): r = est(m, l, u, lab, N=600000, seed=sd); out[k] = dict(P=r[0], err=r[1], relative_to_null=r[0] / null)
# accepted quark models with their directions
H = np.load(os.path.join(ROOT, "data", "toe_pass12985_S.npz"))["H"].astype(float); Fs, hs, Xs = [], [], []
for rep in range(40):
    h = H[rg.integers(len(H), size=40000)]; n = len(h); F = C(n); cu, cd = sz(h[:, :3]) * osc(n), sz(h[:, 3:6]) * osc(n); xu, xd = xo(n), xo(n); s = finish(herm(F, cu), herm(F, cd), xu, xd); o, V = obs(*core(*s)); J = np.abs((V[:, 2, 1] * V[:, 1, 0] * V[:, 2, 0].conj() * V[:, 1, 1].conj()).imag) / np.abs(V[:, 2, 1] * V[:, 1, 0] * V[:, 2, 0] * V[:, 1, 1]); z = (dev(o) <= 1) & (J > .5); Fs.append(F[z]); hs.append(np.concatenate([cu[z], cd[z]], 1)); Xs.append(np.stack([xu[z], xd[z]], 1))
F = np.concatenate(Fs); c_ = np.concatenate(hs); X2 = np.concatenate(Xs); N = len(F); print("quark models with sin(delta) > 0.5:", N); out["quark_models_kept"] = N
ov = np.abs(np.einsum("nia,nib->nab", F.conj(), F)) / np.sqrt(np.einsum("nia,nia->na", F.conj(), F).real[:, :, None] * np.einsum("nia,nia->na", F.conj(), F).real[:, None, :]); out["direction_overlaps"] = {f"{a + 1}{b + 1}": np.percentile(ov[:, a, b], [16, 50, 84]).tolist() for a, b in ((0, 1), (0, 2), (1, 2))}; print("overlaps |<phi_A|phi_B>|:", out["direction_overlaps"])
# (c)
out["edm"] = {}
for kappa in (0., .02, .3):
    q = []
    for M, x, tA in ((c_[:, :3], X2[:, 0], None), (c_[:, 3:], X2[:, 1], None)):
        tt = np.abs(c_[:, 3:]); tt = tt / tt[:, :1] * osc(N); fr = herm(F, tt); fr = fr / np.linalg.norm(fr, axis=(1, 2))[:, None, None]; w, W = np.linalg.eigh(herm(F, M)); k = np.argsort(-np.abs(w), 1); W = np.take_along_axis(W, k[:, None, :], 2); q.append((x[:, None, None] * (E3 + kappa * fr) @ W, np.take_along_axis(w, k, 1)))
    s = (q[0][0], q[1][0], q[0][1], q[1][1]); d1 = 1.5e-16 * np.abs(th3(*s)); d2 = 1.5e-16 * np.abs(g2["theta"](*s, "two-loop")); out["edm"][f"kappa={kappa}"] = dict(published=np.percentile(d1, [16, 50, 84]).tolist(), WR_gluon=np.percentile(d2, [16, 50, 84]).tolist(), above_1em28=float((d2 > 1e-28).mean())); print("(c) kappa", kappa, out["edm"][f"kappa={kappa}"])
# (d)
def lept(F, rank, shared=True, reps=150, pair=None):
    hit = tot = 0; S, B, NO, masses = [], [], [], 0
    for _ in range(reps):
        f = F if shared else C(len(F)); n = len(f); a = np.array([1.225, 2.316]) + rg.uniform(-.9, .9, (n, 2)); ce = np.stack([P10(a.sum(1)), P10(a[:, 0]), np.ones(n)], 1) * osc(n); Me = herm(f, ce); w, Ue = np.linalg.eigh(Me); k = np.argsort(np.abs(w), 1); Ue = np.take_along_axis(Ue, k[:, None, :], 2); w = np.abs(np.take_along_axis(w, k, 1)); me = (np.abs(np.log10(w[:, 1] / w[:, 0] / 16.8)) < .5) & (np.abs(np.log10(w[:, 2] / w[:, 1] / 207)) < .5); masses += me.sum()           # lightest partner = tau
        b = rg.uniform(-3, 3, (n, 3)); cn = P10(b) * osc(n) * np.exp(1j * rg.uniform(0, 2 * np.pi, (n, 3)))
        if rank == 2: drop = rg.integers(3, size=n) if pair is None else np.full(n, pair); cn[np.arange(n), drop] = 0
        Nm = np.einsum("nia,na,nja->nij", f, cn, f); V, m, _ = np.linalg.svd(Nm); m = m[:, ::-1]; X_ = np.einsum("nji,njk->nik", Ue.conj(), V)[:, ::-1, ::-1]; u = np.abs(X_) ** 2                        # rows e mu tau
        ok_ = np.zeros(n, bool)
        for tag, (a1, a2, a3) in (("NO", (0, 1, 2)), ("IO", (1, 2, 0))):
            d21 = m[:, a2] ** 2 - m[:, a1] ** 2; d31 = np.abs(m[:, a3] ** 2 - m[:, a1] ** 2); r = d21 / d31; e3 = u[:, 0, a3]; e2 = u[:, 0, a2] / (1 - e3); m3 = u[:, 1, a3] / (1 - e3); ok = me & (e2 > .2) & (e2 < .45) & (m3 > .35) & (m3 < .65) & (e3 > .011) & (e3 < .044) & (r > .015) & (r < .06); ok_ |= ok; kk = np.sqrt(2.5e-3 / d31[ok]); S += (m[ok].sum(1) * kk).tolist(); B += (np.abs(np.einsum("nij,ni,nj->n", Nm[ok], Ue[ok][:, :, 2].conj(), Ue[ok][:, :, 2].conj())) * kk).tolist(); NO += [tag == "NO"] * int(ok.sum())
        hit += ok_.sum(); tot += n
    return dict(P_mixing_given_masses=float(hit / max(masses, 1)), hits=int(hit), P_masses=masses / tot, normal=float(np.mean(NO)) if NO else None, sum_mnu_eV=np.percentile(S, [16, 50, 84]).tolist() if S else None, mee_eV=np.percentile(B, [16, 50, 84]).tolist() if B else None)
Fb = F if N > 20000 else F[rg.integers(N, size=20000)]; out["leptons"] = {}
for nm, kw in (("shared with quarks, rank 3", dict(rank=3)), ("shared with quarks, rank 2", dict(rank=2)), ("rank 2 without phi_1 (e, d, u direction)", dict(rank=2, pair=0)), ("rank 2 without phi_2", dict(rank=2, pair=1)), ("rank 2 without phi_3", dict(rank=2, pair=2)), ("generic directions, rank 3", dict(rank=3, shared=False))): out["leptons"][nm] = lept(Fb, **kw); print("(d)", nm, {a: (np.round(b, 5).tolist() if isinstance(b, list) else (round(b, 6) if isinstance(b, float) else b)) for a, b in out["leptons"][nm].items()})
# anarchy on the same windows
n = 400000; c = C(n); A_ = (c + c.transpose(0, 2, 1)) / 2; V, m, _ = np.linalg.svd(A_); m = m[:, ::-1]; u = np.abs(V[:, :, ::-1]) ** 2; ok_ = np.zeros(n, bool)
for a1, a2, a3 in ((0, 1, 2), (1, 2, 0)): d21 = m[:, a2] ** 2 - m[:, a1] ** 2; d31 = np.abs(m[:, a3] ** 2 - m[:, a1] ** 2); e3 = u[:, 0, a3]; e2 = u[:, 0, a2] / (1 - e3); m3 = u[:, 1, a3] / (1 - e3); ok_ |= (e2 > .2) & (e2 < .45) & (m3 > .35) & (m3 < .65) & (e3 > .011) & (e3 < .044) & (d21 / d31 > .015) & (d21 / d31 < .06)
out["leptons"]["anarchy"] = dict(P_mixing_given_masses=float(ok_.mean())); print("(d) anarchy", float(ok_.mean()))
# (e) one-loop SM running to 3e16 GeV
mz = 91.19; y = dict(t=163. / 174.1, b=2.86 / 174.1, s=.0545 / 174.1, d=.00271 / 174.1, tau=1.746 / 174.1, mu=.1027 / 174.1, e=4.87e-4 / 174.1); g = np.array([.4616 ** 2, .6520 ** 2, 1.217 ** 2]); b1 = np.array([4.1, -19 / 6, -7.]); L = math.log(3e16 / mz); ns = 4000; y["t"] *= 1.03; kk = 1 / (16 * math.pi ** 2)
for i in range(ns):
    T3 = 3 * (y["t"] ** 2 + y["b"] ** 2) + y["tau"] ** 2; dl = L / ns; gd, ge, gu = g @ [.25, 2.25, 8], g @ [2.25, 2.25, 0], g @ [.85, 2.25, 8]
    n_ = dict(t=y["t"] * (1.5 * (y["t"] ** 2 - y["b"] ** 2) + T3 - gu), b=y["b"] * (1.5 * (y["b"] ** 2 - y["t"] ** 2) + T3 - gd), s=y["s"] * (T3 - gd), d=y["d"] * (T3 - gd), tau=y["tau"] * (1.5 * y["tau"] ** 2 + T3 - ge), mu=y["mu"] * (T3 - ge), e=y["e"] * (T3 - ge))
    for q in y: y[q] += kk * dl * n_[q]
    g = g + kk * dl * 2 * b1 * g ** 2
rat = np.array([y["d"] / y["e"], y["s"] / y["mu"], y["b"] / y["tau"]]); GJ = rat / np.array([3, 1 / 3, 1]); CL = [1 / 3, 1 / 2, 2 / 3, 1, 3 / 2, 2, 3]; spread = lambda r: min(np.ptp(np.log(r / np.array(k))) for k in itertools.product(CL, repeat=3)); sg_ = float(np.ptp(np.log(GJ))); rnd = [spread(np.exp(rg.uniform(-1.3, 1.3, 3))) for _ in range(400)]
out["down_lepton"] = dict(ratios_d_e_s_mu_b_tau=rat.tolist(), divided_by_Georgi_Jarlskog=GJ.tolist(), spread_log=sg_, chance_best_of_7_clebsches_as_good=float(np.mean(np.array(rnd) <= sg_))); print("(e)", out["down_lepton"])
# (f) two-loop gauge running above m_W' in SU3 x SU2L x SU2R x U(1)_BL
q0 = math.sqrt(3 / 8); rep = lambda d3, d2, dr, bl, m=1: dict(d=(d3, d2, dr), x=q0 * bl, m=m); DT = {1: (0, 0), 3: (.5, 4 / 3), 8: (3, 3)}; D2 = {1: (0, 0), 2: (.5, .75), 3: (2, 2)}; dG = [8, 3, 3, 1]; CG = [3, 2, 2, 0]
def TC(r): d3, d2, dr = r["d"]; tot = d3 * d2 * dr; C2 = [DT[d3][1], D2[d2][1], D2[dr][1], r["x"] ** 2]; return [C2[i] * tot / dG[i] for i in range(4)], C2
fam = [rep(3, 2, 1, 1 / 3), rep(3, 1, 2, -1 / 3), rep(1, 2, 1, -1), rep(1, 1, 2, 1)]; p45 = [rep(8, 1, 1, 0), rep(1, 3, 1, 0), rep(1, 1, 3, 0), rep(1, 1, 1, 0), rep(3, 2, 2, -2 / 3, 2), rep(3, 1, 1, 4 / 3, 2)]; p10 = [rep(3, 1, 1, -2 / 3, 2), rep(1, 2, 2, 0)]; hig = [rep(1, 2, 1, 1), rep(1, 1, 2, 1)]
def beta(fs, sc):
    b = np.array([-11 / 3 * c for c in CG]); B = np.diag([-34 / 3 * c * c for c in CG]).astype(float)
    for lst, k1, kf, kg in ((fs, 2 / 3, 2., 10 / 3), (sc, 1 / 3, 4., 2 / 3)):
        for r in lst:
            Tt, C2 = TC(r)
            for i in range(4):
                b[i] += k1 * Tt[i] * r["m"]
                for j in range(4): B[i, j] += r["m"] * Tt[i] * (kf * C2[j] + (kg * CG[i] if i == j else 0))
    return b, B
sm = beta([rep(3, 2, 1, 0), rep(3, 1, 1, 0, 2)] * 3 + [rep(1, 2, 1, 0)] * 3, [rep(1, 2, 1, 0)]); assert abs(sm[0][0] + 7) < 1e-9 and abs(sm[0][1] + 19 / 6) < 1e-9 and abs(sm[1][0, 0] + 26) < 1e-9 and abs(sm[1][1, 1] - 35 / 6) < 1e-9     # SM controls -7, -19/6, -26, 35/6
def yuk(xx, part):                                                        # x (Q Xbar H_L + Q^c X H_R): Y4_l = x^2 N (C2(Q) + C2(X)) / d(G_l)
    s = np.zeros(4)
    for A_, B_, N_ in part: c1, c2 = TC(A_)[1], TC(B_)[1]; s += np.array([N_ * (c1[i] + c2[i]) / dG[i] for i in range(4)])
    return xx * xx * s
YU = [(fam[0], p45[5], 6), (fam[1], p45[5], 6)]; YD = [(fam[0], p10[0], 6), (fam[1], p10[0], 6), (fam[2], p10[1], 4), (fam[3], p10[1], 4)]
A3I, A2I = 8.47 + 7 / (2 * math.pi) * math.log(2.8e10 / mz) + .25, 29.58 + 19 / (12 * math.pi) * math.log(2.8e10 / mz) - .1                # one loop + approximate two-loop shifts; control below: no partners must unify near 3e16 GeV
def run(thr, xu=1., xd=1., two=True):
    vp = 2.8e10; a = np.array([1 / A3I, 1 / A2I, 1 / A2I, 0.]); a[3] = 1 / (3 / a[1] - 2 / a[0]); l = 0.; dl = .01; base = [f for f in fam for _ in range(3)]                  # K = 0 imposed at m_W'
    while a[0] > a[1] and l < 20:
        fs = list(base); Y = np.zeros(4)
        for kind, m in thr:
            if l > math.log(max(m * 9e10 / vp, 1.)): fs += p45 if kind == "U" else p10; Y += yuk(xu, YU) if kind == "U" else yuk(xd, YD)
        b, B = beta(fs, hig); a = a + dl * (a ** 2 / (2 * math.pi) * (b + (B @ a / (4 * math.pi) - Y / (16 * math.pi ** 2) if two else 0))); l += dl
        if a.max() > 1 or a.min() < 0: return None
    return dict(M_G=vp * math.exp(l), inv_alpha=1 / a[1], K2=2 * (1 / a[3] - 3 / a[1] + 2 / a[0]))
hyp = np.median(np.abs(c_), 0); up, dn = np.sort(hyp[:3] * 1.), np.sort(hyp[3:] * 1.); thr = [("U", m) for m in up] + [("D", m) for m in dn]; r0 = run([]); r1 = run(thr); r2 = run(thr, 1., .1); r1l = run(thr, two=False)
assert 1e16 < r0["M_G"] < 8e16, r0; out["unification"] = dict(partner_masses_over_vprime=dict(up=up.tolist(), down=dn.tolist()), no_partners=r0, partners=r1, partners_small_xd=r2, one_loop=r1l, shift_Mt_GeV=.092 * (r1["K2"] - r0["K2"]) if r1 else None, shift_Mt_small_xd=.092 * (r2["K2"] - r0["K2"]) if r2 else None); print("(f)", out["unification"])
# (g) numbers with the published estimates of 2007.12711
v, vp = 174.1, 9e10; ylim = lambda M: math.sqrt(5e-9 * (M / 3) ** -5) * M * 1e-6 / v; yt, yb, yta = .45, .0065, .0102; eft = 3 * yt * yb * yta / (16 * math.pi ** 2) ** 2 * .25; uv = (yt * yb * yta) ** 3 / (16 * math.pi ** 2) ** 2
out["dark_matter"] = dict(y_limit={f"{m} keV": ylim(m) for m in (3, 10, 30)}, loop_EFT_cut_at_vprime=eft, loop_partners_below_vprime=uv, third_family_D_partner_over_vprime_at_xd={str(x): x * x / yb for x in (1., .3, .1)}, M_N2_N3_GeV=[m * 1e-9 * (vp / v) ** 2 for m in (.0087, .05)], leptogenesis_enhancement_needed=48, natural_cancellation_max=100); print("(g)", out["dark_matter"])
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12985_tests.json"), "w"), indent=1, default=float)
