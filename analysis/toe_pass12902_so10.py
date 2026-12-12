"""Pass 12902 (Claude track), SO(10) part: one-loop GUT thresholds of the pseudo-Goldstone hybrid.
 Model (Passes 12714-12718): gauged SO(10); Sigma-sector 45 + 54 with W = m tr S45^2 + mu tr S54^2 + l tr(S45^2 S54) + k tr S54^3
 (vacuum S45 = a T_BL, S54 = s diag(1_6, -3/2 1_4), Pass 12717), H-sector 16 + 16bar with an SU(5)-singlet VEV v_H (no cross couplings).
 Heavy spectrum:
   * chiral: the |eigenvalues| of the 99 x 99 Hessian of the Sigma sector (30 zero modes = Goldstones, checked); the H-sector's massive
     states are SM singlets and (if lifted) a degenerate SU(5) 5 + 5bar, both universal at one loop, so they drop out of delta;
   * vector: 33 massive vector multiplets with mass^2 = eigenvalues of 2 g^2 (<[T,S45],[T',S45]> + <[T,S54],[T',S54]>
     + v_H^2 (<rho(T)h, rho(T')h> + <rho(T)hb, rho(T')hb>)), rho = spinor representation (Clifford algebra, checked homomorphism);
     each contributes -2 s (vector -3 s, eaten chiral + s);
   * the uneaten Goldstone combinations are the light Q + U already in the hybrid reference (delta0 = +0.26, M12 = 4.1e16, Pass 12705).
 SM Dynkin weights per state s1 = 3/5 <Y^2>, s2 = <C2>/3, s3 = <C3>/8 (as in Pass 12901). Overall scale fixed by alpha1 = alpha2 at M12;
 output = shift of delta (alpha3 mismatch), the X (3,2)_{-5/6} and X' (3,2)_{1/6} vector masses and tau(p -> e+ pi0).
 Scan: m = 1, l log-uniform [0.1, 3], mu, k uniform [-3, 3] (a^2 > 0), r = v_H / a log-uniform [0.03, 30]; g_G = sqrt(4 pi / 23.16).
usage: py -3 analysis/toe_pass12902_so10.py   (~1 min)"""
import json, math, os, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
t0 = time.time(); res = {}
n = 10
A45 = []
for i in range(n):
    for j in range(i + 1, n):
        M = np.zeros((n, n)); M[i, j], M[j, i] = 1, -1; A45.append(M / math.sqrt(2))
S54 = []
for i in range(n):
    for j in range(i + 1, n):
        M = np.zeros((n, n)); M[i, j] = M[j, i] = 1; S54.append(M / math.sqrt(2))
for i in range(n - 1):
    dd = np.zeros(n); dd[:i + 1] = 1; dd[i + 1] = -(i + 1); S54.append(np.diag(dd) / np.linalg.norm(dd))
A45, S54 = np.array(A45), np.array(S54)
cplx = lambda A: np.block([[A.real, -A.imag], [A.imag, A.real]])
TBL = cplx(1j * np.diag([1, 1, 1, 0, 0])); Yg = cplx(1j * np.diag([-1 / 3] * 3 + [1 / 2] * 2)); J = cplx(1j * np.eye(5))
gm = []
for a_ in range(3):
    for b_ in range(a_ + 1, 3):
        m_ = np.zeros((3, 3), complex); m_[a_, b_] = m_[b_, a_] = 1; gm.append(m_)
        m_ = np.zeros((3, 3), complex); m_[a_, b_] = -1j; m_[b_, a_] = 1j; gm.append(m_)
gm += [np.diag([1, -1, 0]).astype(complex), np.diag([1, 1, -2]).astype(complex) / math.sqrt(3)]
Z32, Z23, Z22 = np.zeros((3, 2)), np.zeros((2, 3)), np.zeros((2, 2))
S3 = [cplx(1j * np.block([[h / 2, Z32], [Z23, Z22]])) for h in gm]
pa = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]
S2 = [cplx(1j * np.block([[np.zeros((3, 3)), Z32], [Z23, h / 2]])) for h in pa]
comm = lambda X, Y: X @ Y - Y @ X

# ---- representation matrices of the SM generators on the 45 (adjoint) and 54 (symmetric), orthonormal Frobenius coordinates
ad45 = lambda X: np.einsum("aij,bij->ab", A45, np.array([comm(X, B) for B in A45]))
ad54 = lambda X: np.einsum("aij,bij->ab", S54, np.array([comm(X, B) for B in S54]))
Cas = {}
for nm, rep in (("45", ad45), ("54", ad54)):
    Cas[nm] = dict(Y2=-rep(Yg) @ rep(Yg), C2=-sum(rep(g) @ rep(g) for g in S2), C3=-sum(rep(g) @ rep(g) for g in S3))
blk = lambda a, b: np.block([[a, np.zeros((a.shape[0], b.shape[1]))], [np.zeros((b.shape[0], a.shape[1])), b]])
C99 = {k: blk(Cas["45"][k], Cas["54"][k]) for k in ("Y2", "C2", "C3")}


def sidx(V, C):
    return np.stack([np.einsum("ik,ij,jk->k", V, C["Y2"], V) * 3 / 5, np.einsum("ik,ij,jk->k", V, C["C2"], V) / 3,
                     np.einsum("ik,ij,jk->k", V, C["C3"], V) / 8], axis=1)


# sanity: a whole 45 has index 8 for each factor (adjoint of SO(10) in GUT normalisation: T(45) = 8)
s45 = sidx(np.eye(45), Cas["45"]).sum(0); s54 = sidx(np.eye(54), Cas["54"]).sum(0)
print(f"index check: 45 -> {np.round(s45, 6)}, 54 -> {np.round(s54, 6)} (expected 8 and 12)")
assert np.allclose(s45, 8) and np.allclose(s54, 12)

# ---- spinor representation (Jordan-Wigner Clifford algebra), coordinates (x1..x5, y1..y5) -> Gamma_{2k-1}, Gamma_{2k}
X_, Y_, Zp, I2 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2)


def kron(*ms):
    out = np.eye(1)
    for m_ in ms: out = np.kron(out, m_)
    return out


Gam = [None] * 10
for k in range(5):
    Gam[k] = kron(*([Zp] * k + [X_] + [I2] * (4 - k)))
    Gam[5 + k] = kron(*([Zp] * k + [Y_] + [I2] * (4 - k)))
for i in range(10):
    for j in range(10):
        assert np.allclose(Gam[i] @ Gam[j] + Gam[j] @ Gam[i], 2 * (i == j) * np.eye(32))
rho = lambda A: 0.25 * sum(A[i, j] * Gam[i] @ Gam[j] for i in range(10) for j in range(10) if i != j)
for a_, b_ in ((0, 7), (3, 40), (12, 33)):
    assert np.allclose(comm(rho(A45[a_]), rho(A45[b_])), rho(comm(A45[a_], A45[b_])))
G11 = kron(*([Zp] * 5)) * 1.0 + 0j
chi = np.real(np.diag(G11)); P16 = np.diag(chi > 0).astype(float)
tr16 = np.real(np.trace(P16 @ rho(A45[5]).conj().T @ rho(A45[5]) @ P16))
print(f"spinor: homomorphism checked; index of the 16 for a unit generator = {tr16:.3f} (expected 2)")
assert abs(tr16 - 2) < 1e-9
# SU(5) singlets in the 32: common null space of the su(5) generators (commutant of J, minus J)
Cm = np.array([comm(J, g).ravel() for g in A45]).T
_, sv, vh = np.linalg.svd(Cm); u5 = [np.tensordot(v, A45, 1) for v in vh[np.sum(sv > 1e-9):]]
Jn = J / np.linalg.norm(J); u5 = [g - np.sum(g * Jn) * Jn for g in u5]; u5 = [g for g in u5 if np.linalg.norm(g) > 1e-9]
assert len(u5) == 25
_, sv, vh = np.linalg.svd(np.vstack([rho(g) for g in u5])); ns = vh[np.sum(sv > 1e-9):].conj()
assert ns.shape[0] == 2
hs = [v / np.linalg.norm(v) for v in ns]; ch = [np.real(v.conj() @ G11 @ v) for v in hs]
h, hb = (hs[0], hs[1]) if ch[0] > 0 else (hs[1], hs[0])
assert abs(abs(ch[0]) - 1) < 1e-9 and ch[0] * ch[1] < 0
nb = sum(np.linalg.norm(rho(g) @ h) > 1e-9 for g in A45)
print(f"SU(5)-singlet spinors found (one in 16, one in 16bar); generators that move h: {nb}")
RH = np.array([rho(g) @ h for g in A45]); RHB = np.array([rho(g) @ hb for g in A45])
GH = np.real(RH.conj() @ RH.T + RHB.conj() @ RHB.T)                       # H-sector gram per unit v_H^2
assert np.linalg.matrix_rank(GH, tol=1e-9) == 21

GG = math.sqrt(4 * math.pi / 23.16); M12 = 4.1e16; aGinv = 23.16; DELTA0 = 0.26
CV = {k: v for k, v in Cas["45"].items()}                                  # vector weights: adjoint rep on generator coordinates


def vacuum(m, mu, lam, kap):
    s = -m / lam; a2 = (2 * mu * s - 1.5 * kap * s ** 2) / (0.4 * lam)
    if a2 <= 0: return None
    S0 = math.sqrt(a2) * TBL; P0 = s * np.diag([1] * 3 + [-1.5] * 2 + [1] * 3 + [-1.5] * 2)
    return S0, P0, math.sqrt(a2)


def hessian(S0, P0, m, mu, lam, kap):
    tAA = np.einsum("aij,bji->ab", A45, A45); tSS = np.einsum("aij,bji->ab", S54, S54)
    AAP = np.einsum("aij,bjk,ki->ab", A45, A45, P0); SSP = np.einsum("aij,bjk,ki->ab", S54, S54, P0)
    HAA = 2 * m * tAA + lam * (AAP + AAP.T)
    AS = np.einsum("aij,jk->aik", A45, S0) + np.einsum("ij,ajk->aik", S0, A45)
    HAS = lam * np.einsum("aij,bji->ab", AS, S54)
    HSS = 2 * mu * tSS + 3 * kap * (SSP + SSP.T)
    gA = 2 * m * np.einsum("aij,ji->a", A45, S0) + lam * np.einsum("aij,ji->a", AS, P0)
    gS = 2 * mu * np.einsum("aij,ji->a", S54, P0) + lam * np.einsum("aij,ji->a", S54, S0 @ S0) + 3 * kap * np.einsum("aij,ji->a", S54, P0 @ P0)
    return np.block([[HAA, HAS], [HAS.T, HSS]]), np.linalg.norm(np.concatenate([gA, gS]))


def thresholds(m, mu, lam, kap, r, gs=1.0, detail=False):
    v = vacuum(m, mu, lam, kap)
    if v is None: return None
    S0, P0, a = v
    H, gn = hessian(S0, P0, m, mu, lam, kap)
    ev, U = np.linalg.eigh(H); av = np.abs(ev); zm = av < 1e-8 * av.max()
    D = np.array([np.concatenate([np.einsum("aij,ij->a", A45, comm(T, S0)), np.einsum("aij,ij->a", S54, comm(T, P0))]) for T in A45]).T
    gram = 2 * (GG * gs) ** 2 * (D.T @ D + (r * a) ** 2 * GH)
    mu2, W = np.linalg.eigh(gram); hv = mu2 > 1e-9 * mu2.max()
    sc, svv = sidx(U[:, ~zm], C99), sidx(W[:, hv], CV)
    ms = np.concatenate([av[~zm], np.sqrt(mu2[hv])]); bs = np.vstack([sc, -2 * svv]); L = np.log(ms)
    tot = bs.sum(0)
    chk_chi = float(np.ptp(sidx(U, C99).sum(0))); chk_vec = float(np.ptp(svv.sum(0) + sidx(W[:, ~hv], CV).sum(0)))
    lns = -((bs[:, 0] - bs[:, 1]) @ L) / (tot[0] - tot[1])
    Dl = (bs * (L + lns)[:, None]).sum(0) / (2 * math.pi)
    Mphys = M12 * np.exp(L + lns)
    # vector masses by channel: Y^2 weight per state of the vector eigenvector, |Y| = 5/6 -> X, 1/6 -> X'
    yv = np.einsum("ik,ij,jk->k", W[:, hv], CV["Y2"], W[:, hv]); c3v = np.einsum("ik,ij,jk->k", W[:, hv], CV["C3"], W[:, hv])
    Mv = Mphys[int((~zm).sum()):]
    MX = Mv[np.abs(yv - 25 / 36) < 1e-6]; MXp = Mv[(np.abs(yv - 1 / 36) < 1e-6) & (np.abs(c3v - 4 / 3) < 1e-6)]
    out = dict(zero_modes=int(zm.sum()), grad=float(gn), n_vec=int(hv.sum()), shift=float(Dl[2] - Dl[0]), delta=DELTA0 + float(Dl[2] - Dl[0]),
               chk_chi=chk_chi, chk_vec=chk_vec, MX=float(MX.min()) if len(MX) else None, MXp=float(MXp.min()) if len(MXp) else None,
               M_heavy_max=float(Mphys.max()), M_heavy_min=float(Mphys.min()), a_over_m=a / m)
    if out["MX"]:
        Meff = (np.sum(1 / MX ** 2) / len(MX)) ** -0.5
        out["tau_p"] = 1.6e34 * (Meff / 1e16) ** 4 * (aGinv / 25) ** 2
    if detail:
        lab = {}
        for k in np.where(~zm)[0]:
            w_ = sidx(U[:, [k]], C99)[0]; lab.setdefault(round(float(av[k]), 4), np.zeros(3)); lab[round(float(av[k]), 4)] += w_
        out["chiral_levels"] = {str(k): [round(float(x), 4) for x in vv] for k, vv in sorted(lab.items())}
    return out


# ---- (a) Pass 12717 point, check against its spectrum
o = thresholds(1.0, -1.3, 1.0, 0.5, 1.0, detail=True)
print(f"(a) Pass 12717 point (m, mu, l, k) = (1, -1.3, 1, 0.5), v_H = a: zero modes {o['zero_modes']}, |dW| = {o['grad']:.1e}, {o['n_vec']} massive vectors; "
      f"universality checks {o['chk_chi']:.1e}/{o['chk_vec']:.1e}")
print(f"(a) chiral levels (mass in units of m: summed s1,s2,s3): {o['chiral_levels']}")
print(f"(a) delta shift {o['shift']:+.3f} -> delta = {o['delta']:+.3f}; M_X = {o['MX']:.2e}, M_X' = {o['MXp']:.2e}, tau_p = {o['tau_p']:.1e} yr")
assert o["zero_modes"] == 30 and o["grad"] < 1e-9 and o["n_vec"] == 33 and o["chk_chi"] < 1e-9 and o["chk_vec"] < 1e-9
res["pass12717_point"] = o
g_dep = [thresholds(1.0, -1.3, 1.0, 0.5, 1.0, gs=f)["shift"] for f in (0.5, 2.0)]
r_dep = {str(r): thresholds(1.0, -1.3, 1.0, 0.5, r)["shift"] for r in (0.03, 0.1, 0.3, 1, 3, 10, 30)}
print(f"(a) g x0.5 / x2: {g_dep[0]:+.3f} / {g_dep[1]:+.3f};  v_H/a dependence: { {k: round(v, 3) for k, v in r_dep.items()} }")
res["pass12717_point"].update(g_half_double=g_dep, r_dependence=r_dep)

# ---- (b) scan
rng = np.random.default_rng(12902); rows = []
while len(rows) < 3000:
    lam = math.exp(rng.uniform(math.log(0.1), math.log(3))); mu = rng.uniform(-3, 3); kap = rng.uniform(-3, 3); r = math.exp(rng.uniform(math.log(0.03), math.log(30)))
    o = thresholds(1.0, mu, lam, kap, r)
    if o is None: continue
    if o["zero_modes"] != 30 or o["grad"] > 1e-8: continue
    o.update(lam=lam, mu=mu, kap=kap, r=r); rows.append(o)
assert all(o["chk_chi"] < 1e-8 and o["chk_vec"] < 1e-8 for o in rows)
d = np.array([o["delta"] for o in rows]); tp = np.array([o["tau_p"] for o in rows]); rr = np.array([o["r"] for o in rows])
f05 = float(np.mean(np.abs(d) < 0.5)); fHK = float(np.mean(tp < 1e35)); fSK = float(np.mean(tp < 2.4e34))
both = float(np.mean((np.abs(d) < 0.5) & (tp > 2.4e34)))
print(f"(b) {len(rows)} vacua: delta median {np.median(d):+.2f}, IQR {np.percentile(d, 25):+.2f} to {np.percentile(d, 75):+.2f}, range {d.min():+.2f} to {d.max():+.2f}; "
      f"|delta| < 0.5 in {f05:.0%}")
print(f"(b) tau(p -> e+ pi0): median {np.median(tp):.1e} yr; < Super-K 2.4e34 in {fSK:.0%}; < Hyper-K reach 1e35 in {fHK:.0%}; |delta| < 0.5 and allowed: {both:.0%}")
bins = [(0.03, 0.3), (0.3, 3), (3, 30)]
byr = []
for lo, hi in bins:
    sel = (rr >= lo) & (rr < hi)
    byr.append(dict(r_lo=lo, r_hi=hi, n=int(sel.sum()), median_delta=float(np.median(d[sel])), frac_ok=float(np.mean(np.abs(d[sel]) < 0.5)),
                    median_tau=float(np.median(tp[sel]))))
    print(f"(b) v_H/a in [{lo}, {hi}): n = {sel.sum()}, median delta {np.median(d[sel]):+.2f}, |delta|<0.5 {np.mean(np.abs(d[sel]) < 0.5):.0%}, median tau {np.median(tp[sel]):.1e}")
okHK = float(np.mean((np.abs(d) < 0.5) & (tp > 2.4e34) & (tp < 1e35)))
print(f"(b) |delta| < 0.5, Super-K-allowed and inside Hyper-K reach: {okHK:.0%}")
ok = np.abs(d) < 0.5; vis = tp < 1e35
tau_min_ok = float(tp[ok].min()); d_vis = d[vis]
print(f"(b) why: lowest tau among |delta| < 0.5 = {tau_min_ok:.1e} yr; the {vis.sum()} points with tau < 1e35 have delta {np.median(d_vis):+.2f} "
      f"(median), {d_vis.min():+.2f} to {d_vis.max():+.2f}; corr(log tau, delta) = {np.corrcoef(np.log(tp), d)[0, 1]:+.2f}")
from scipy.stats import spearmanr
par = {"ln l": np.log([o["lam"] for o in rows]), "mu": np.array([o["mu"] for o in rows]), "k": np.array([o["kap"] for o in rows]),
       "ln r": np.log(rr), "ln(a/m)": np.log([o["a_over_m"] for o in rows]), "ln(M_heavy max/min)": np.log([o["M_heavy_max"] / o["M_heavy_min"] for o in rows])}
corr = {k: float(spearmanr(v, d)[0]) for k, v in par.items()}
spr = par["ln(M_heavy max/min)"] / math.log(10)
print(f"(c) Spearman correlation of delta with: { {k: round(v, 2) for k, v in corr.items()} }")
print(f"(c) |delta| < 0.5 for heavy-spectrum spread < 1 decade: {np.mean(np.abs(d[spr < 1]) < 0.5):.0%} (n={int((spr < 1).sum())}); 1-2 decades: "
      f"{np.mean(np.abs(d[(spr >= 1) & (spr < 2)]) < 0.5):.0%}; > 2 decades: {np.mean(np.abs(d[spr >= 2]) < 0.5):.0%} (n={int((spr >= 2).sum())})")
res["correlations"] = dict(spearman=corr, frac_ok_spread_lt1=float(np.mean(np.abs(d[spr < 1]) < 0.5)), frac_ok_spread_gt2=float(np.mean(np.abs(d[spr >= 2]) < 0.5)))
res["scan"] = dict(n=len(rows), delta_median=float(np.median(d)), delta_p25=float(np.percentile(d, 25)), delta_p75=float(np.percentile(d, 75)),
                   delta_min=float(d.min()), delta_max=float(d.max()), frac_abs_delta_lt_0p5=f05, tau_median=float(np.median(tp)),
                   frac_tau_lt_SK=fSK, frac_tau_lt_1e35=fHK, frac_ok_and_SK_allowed=both, frac_ok_SK_allowed_HK_visible=okHK, tau_min_with_abs_delta_lt_0p5=tau_min_ok,
                   delta_of_HK_visible=[float(np.min(d_vis)), float(np.median(d_vis)), float(np.max(d_vis))], by_vH_over_a=byr,
                   rows=[{k: o[k] for k in ("lam", "mu", "kap", "r", "delta", "MX", "MXp", "tau_p")} for o in rows[:400]])
res["meta"] = dict(delta0=DELTA0, M12=M12, g_G=GG, alpha_G_inv=aGinv,
                   note="one-loop SUSY thresholds of the gauged-SO(10) pseudo-Goldstone hybrid (45+54 Sigma sector, 16+16bar H sector with "
                        "SU(5)-singlet VEV); H-sector massive chiral states are SM singlets or a degenerate 5+5bar and drop out; "
                        "tau from the X (3,2)_{-5/6} vectors with the Pass 12717 formula (factor-10 hadronic uncertainty)")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12902_so10.json"), "w"), indent=1, default=float)
print(f"wrote data/toe_pass12902_so10.json ({time.time() - t0:.0f} s)")
