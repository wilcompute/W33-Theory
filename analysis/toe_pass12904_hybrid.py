"""Pass 12904 (Claude track): pseudo-Goldstone hybrid, (1) heavy-sector Yukawa two-loop term, (2) lattice proton-decay matrix elements and the
 proton-lifetime normalisation erratum, (3) JUNO-ready ordering factor for A.
 Re-uses Pass 12903 (exec of toe_pass12903_so10.py up to its control section, which itself loads Pass 12902's model).
 (1) Martin-Vaughn: d alpha_a^-1/d ln mu = -(1/2 pi) [b_a + sum_b B_ab alpha_b/(4 pi) - C^Y_a/(16 pi^2)],
     C^Y_a = sum_ijk Y^ijk Y_ijk C_a(k)/d(G_a), Y^ijk = d^3 W (W = m tr S45^2 + mu tr S54^2 + l tr(S45^2 S54) + k tr S54^3, canonical
     Frobenius-orthonormal fields). In the mass basis each triple (ijk) is active above max(M_i, M_j, M_k) (leading log); its non-universal
     piece enters the threshold like a state of mass max(M_ijk). Zero modes (Goldstones) are bracketed: (i) treated as light (the triple runs
     above the heavier massive members), (ii) treated as heavier than everything (triples with a zero mode drop out).
     Check: summed over all triples the Yukawa piece is SO(10)-universal (asserted). Subsample: the first 600 vacua of Pass 12902's scan.
     H-sector couplings are not specified by the model and are not included.
 (2) Lattice W0 (MS-bar 2 GeV, continuum) from Yoo et al. arXiv:2111.01608 Table 8 (LR elements, verbatim):
     <pi+|(ud)_L d_R|p> = -0.159, <K0|(us)_L u_R|p> = 0.0854, <K+|(us)_L d_R|p> = -0.0398, <K+|(ud)_L s_R|p> = -0.109;
     <pi0|..|p> = <pi+|..|p>/sqrt 2 (isospin, their eq. 10); width m_N/(32 pi) (1 - m_P^2/m_N^2)^2 |sum C W0|^2 (their eq. 2).
     Normalisation erratum: Passes 12717-12903 used tau(e+pi0) = 1.6e34 yr (M_X/1e16)^4 (alpha_G^-1/25)^2 (unsourced); the SUSY-GUT review
     arXiv:2202.01404 gives 1e35 yr (M_X/1e16)^4; the direct lattice estimate below (C = g^2/M_X^2 x flavour factor after Fierz, A_L = 1.25,
     A_S = 1.3-1.5) is longer still. All earlier hybrid lifetimes were therefore too SHORT by >= 6.25 (the conservative direction).
 (3) A's ordering factor K for a future decisive JUNO result: K(NO) = P_A(NO)/(1/2), K(IO) = P_A(IO)/(1/2).
usage: py -3 analysis/toe_pass12904_hybrid.py   (~6 min)"""
import json, math, os, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "toe_pass12903_so10.py"), encoding="utf-8").read()
src = src[:src.index("# ---- control")]
G3 = {"__file__": os.path.join(HERE, "toe_pass12903_so10.py"), "__name__": "p12903"}
exec(compile(src, "toe_pass12903_so10_head", "exec"), G3)
T0 = time.time(); res = {}
A45, S54, C99, CV, GH, GG, M12, aGinv, DELTA0 = (G3[k] for k in ("A45", "S54", "C99", "CV", "GH", "GG", "M12", "aGinv", "DELTA0"))
vacuum, hessian, comm, sidx, Bmat, OPS99, PROD99, OPSV, PRODV = (G3[k] for k in ("vacuum", "hessian", "comm", "sidx", "Bmat", "OPS99", "PROD99", "OPSV", "PRODV"))
DIMG = G3["DIMG"]; aG = 1 / aGinv

# ---- cubic tensors of W (independent of the vacuum): Y = lam * YL + kap * YK
n45, n54 = 45, 54; NF = 99
YL = np.zeros((NF, NF, NF)); YK = np.zeros((NF, NF, NF))
AAS = np.einsum("aij,bjk,cki->abc", A45, A45, S54)                       # tr(A_a A_b S_c)
for a in range(n45):
    for b in range(n45):
        v = AAS[a, b] + AAS[b, a]                                          # d^3 tr(S45^2 S54)/dA_a dA_b dS_c
        YL[a, b, 45:] += v; YL[a, 45:, b] += v; YL[45:, a, b] += v
SSS = np.einsum("aij,bjk,cki->abc", S54, S54, S54)
YK[45:, 45:, 45:] = 3 * (SSS + SSS.transpose(0, 2, 1))                     # d^3 tr S^3 = sum over the 6 orderings
assert np.allclose(YL, YL.transpose(1, 0, 2)) and np.allclose(YL, YL.transpose(2, 1, 0)) and np.allclose(YK, YK.transpose(1, 2, 0))
# check against the Hessian: H(phi) - H(phi0) = Y . (phi - phi0) for the cubic part
rng0 = np.random.default_rng(1); ph = rng0.normal(size=NF)
lam_t, kap_t = 0.7, -1.1
def W3(f):
    S_ = np.einsum("a,aij->ij", f[:45], A45); P_ = np.einsum("a,aij->ij", f[45:], S54)
    return lam_t * np.trace(S_ @ S_ @ P_) + kap_t * np.trace(P_ @ P_ @ P_)
cub = np.einsum("abc,a,b,c->", lam_t * YL + kap_t * YK, ph, ph, ph) / 6
assert abs(cub - W3(ph)) < 1e-9 * max(1, abs(cub)), (cub, W3(ph))
print(f"cubic tensors built and checked against W itself ({time.time() - T0:.0f} s)")
CAS_ops = [OPS99[0], OPS99[1], OPS99[2]]                                   # 3/5 Y^2, C2, C3 on the 99


def thr_yuk(m, mu, lam, kap, r):
    v = vacuum(m, mu, lam, kap)
    if v is None: return None
    S0, P0, a = v
    H, gn = hessian(S0, P0, m, mu, lam, kap)
    ev, U = np.linalg.eigh(H); av = np.abs(ev); zm = av < 1e-8 * av.max()
    D = np.array([np.concatenate([np.einsum("aij,ij->a", A45, comm(T, S0)), np.einsum("aij,ij->a", S54, comm(T, P0))]) for T in A45]).T
    gram = 2 * GG ** 2 * (D.T @ D + (r * a) ** 2 * GH)
    mu2, Wv = np.linalg.eigh(gram); hv = mu2 > 1e-9 * mu2.max()
    if zm.sum() != 30 or gn > 1e-8 or hv.sum() != 33: return None
    sc, svv = sidx(U[:, ~zm], C99), sidx(Wv[:, hv], CV)
    ms = np.concatenate([av[~zm], np.sqrt(mu2[hv])]); L = np.log(ms)
    b1 = np.vstack([sc, -2 * svv])
    Bc, Bv = Bmat(U[:, ~zm], OPS99, PROD99), Bmat(Wv[:, hv], OPSV, PRODV)
    B2 = np.concatenate([Bc, -2.0 * Bv]).sum(2) * aG / (4 * math.pi)
    # Yukawa: rotate Y to the mass basis
    Y = lam * YL + kap * YK
    Ym = np.einsum("abc,ai,bj,ck->ijk", Y, U, U, U, optimize=True)
    cdiag = np.stack([np.einsum("ik,ij,jk->k", U, CAS_ops[s], U) / DIMG[s] for s in range(3)], 1)   # C_a(k)/d(G_a) per mass state
    Y2 = Ym ** 2
    tot = np.einsum("ijk,ka->a", Y2, cdiag)                                  # full sum (should be universal)
    Pfull = np.einsum("abc,abd->cd", Y, Y)
    tot_exact = np.array([np.trace(Pfull @ CAS_ops[s]) / DIMG[s] for s in range(3)])
    mass = av.copy()
    out = {}
    for lab, zval in (("zero_modes_light", 0.0), ("zero_modes_heavy", None)):
        mm = mass.copy()
        if zval is None:
            keep = ~zm
            Mmax = np.maximum.outer(np.maximum.outer(mm, mm), mm)
            mask = keep[:, None, None] & keep[None, :, None] & keep[None, None, :]
        else:
            mm[zm] = zval
            Mmax = np.maximum.outer(np.maximum.outer(mm, mm), mm)
            mask = Mmax > 0
        wY = np.einsum("ijk,ka->ijka", Y2 * mask, cdiag)                    # per triple, per factor
        Lt = np.log(np.where(mask, Mmax, 1.0))
        yk = -np.einsum("ijka,ijk->a", wY, Lt) / (16 * math.pi ** 2)        # sum_t w_t ln M_t (b' = -C^Y/16pi^2)
        ysum = -wY.sum((0, 1, 2)) / (16 * math.pi ** 2)
        # refit scale with one-loop + gauge two-loop + Yukawa: Delta_a = [sum_k bt_k (L_k + lns) + yk + ysum lns]/(2 pi)
        bt = b1 + B2
        lns = -(((bt[:, 0] - bt[:, 1]) @ L) + (yk[0] - yk[1])) / ((bt[:, 0] - bt[:, 1]).sum() + ysum[0] - ysum[1])
        Dl = ((bt * (L + lns)[:, None]).sum(0) + yk + ysum * lns) / (2 * math.pi)
        out[lab] = DELTA0 + float(Dl[2] - Dl[0])
    bt = b1 + B2
    lns = -((bt[:, 0] - bt[:, 1]) @ L) / (bt[:, 0] - bt[:, 1]).sum()
    Dl = (bt * (L + lns)[:, None]).sum(0) / (2 * math.pi)
    out["gauge2"] = DELTA0 + float(Dl[2] - Dl[0])
    out["univ_yuk"] = float(np.ptp(tot_exact)); out["univ_diag"] = float(np.ptp(tot)); out["diag_vs_exact"] = float(np.max(np.abs(tot - tot_exact)))
    out["CY_total"] = float(tot_exact[0])
    return out


rng = np.random.default_rng(12902); rows = []; tried = 0
while len(rows) < 600:
    lam = math.exp(rng.uniform(math.log(0.1), math.log(3))); mu = rng.uniform(-3, 3); kap = rng.uniform(-3, 3); r = math.exp(rng.uniform(math.log(0.03), math.log(30)))
    v = vacuum(1.0, mu, lam, kap)
    if v is None: continue
    o = thr_yuk(1.0, mu, lam, kap, r)
    if o is None: continue
    o.update(lam=lam, mu=mu, kap=kap, r=r); rows.append(o)
    if len(rows) % 100 == 0: print(f"  {len(rows)} vacua ({time.time() - T0:.0f} s)", flush=True)
ref = json.load(open(os.path.join(ROOT, "data", "toe_pass12903_so10.json")))
uy = max(o["univ_yuk"] / max(1e-12, abs(o["CY_total"])) for o in rows)
print(f"(1) Yukawa piece SO(10)-universal when summed over all triples: max relative spread {uy:.1e}; diagonal-Casimir approximation error "
      f"max {max(o['diag_vs_exact'] / max(1e-12, abs(o['CY_total'])) for o in rows):.1e} (relative)")
assert uy < 1e-8
g2 = np.array([o["gauge2"] for o in rows])
YY = {lab: np.array([o[lab] for o in rows]) for lab in ("zero_modes_light", "zero_modes_heavy")}
yres = dict(n=len(rows), frac_gauge2=float(np.mean(np.abs(g2) < 0.5)))
for lab, dv in YY.items():
    dd = dv - g2
    yres[lab] = dict(frac=float(np.mean(np.abs(dv) < 0.5)), shift_median=float(np.median(dd)), shift_p05=float(np.percentile(dd, 5)),
                     shift_p95=float(np.percentile(dd, 95)), shift_absmax=float(np.max(np.abs(dd))))
    print(f"(1) Yukawa two-loop ({lab}): delta shift median {np.median(dd):+.3f}, 90% {np.percentile(dd, 5):+.3f} to {np.percentile(dd, 95):+.3f}, "
          f"max |shift| {np.max(np.abs(dd)):.2f}; |delta| < 0.5: {np.mean(np.abs(dv) < 0.5):.1%} (gauge two-loop only, same 600: {np.mean(np.abs(g2) < 0.5):.1%})")
from scipy.stats import spearmanr
kk = np.array([o["kap"] for o in rows]); ll = np.array([o["lam"] for o in rows])
yres["spearman_shift_vs_kappa2"] = float(spearmanr(kk ** 2 + ll ** 2, np.abs(YY["zero_modes_light"] - g2))[0])
cmax = np.maximum(np.abs(ll), np.abs(kk))
sub = {}
for cut in (0.5, 1.0, 1.5, 3.0):
    sel = cmax <= cut
    sub[str(cut)] = dict(n=int(sel.sum()), frac_gauge2=float(np.mean(np.abs(g2[sel]) < 0.5)),
                         frac_light=float(np.mean(np.abs(YY["zero_modes_light"][sel]) < 0.5)), frac_heavy=float(np.mean(np.abs(YY["zero_modes_heavy"][sel]) < 0.5)),
                         shift_p90_abs=float(np.percentile(np.abs(YY["zero_modes_light"][sel] - g2[sel]), 90)))
    print(f"(1) max(|l|,|k|) <= {cut}: n = {sel.sum()}; |delta| < 0.5: gauge two-loop {sub[str(cut)]['frac_gauge2']:.0%}, + Yukawa "
          f"{sub[str(cut)]['frac_light']:.0%} / {sub[str(cut)]['frac_heavy']:.0%} (zero modes light / heavy); 90% of |Yukawa shift| < {sub[str(cut)]['shift_p90_abs']:.2f}")
yres["by_coupling_cut"] = sub
# perturbativity: one-loop running of the largest coupling, beta ~ kap^3 c/(16 pi^2); Landau pole within ln(M_Pl/M_GUT) ~ 5 when kap^2 > 8 pi^2/(c 5)
yres["rows"] = [dict(lam=o["lam"], mu=o["mu"], kap=o["kap"], r=o["r"], gauge2=o["gauge2"], yl=o["zero_modes_light"], yh=o["zero_modes_heavy"]) for o in rows]
res["yukawa_two_loop"] = yres

# ---- (2) lattice channels
W = dict(pi0=0.159 / math.sqrt(2), pip=0.159, K0=0.0854, Kp_usd=0.0398, Kp_uds=0.109)
MP, MPI, MK = 0.93827, 0.13498, 0.49368
VUD, VUS = 0.9737, 0.2245
ps = lambda mP: (1 - mP ** 2 / MP ** 2) ** 2


def lat_rates(k1, k2):
    """widths up to the common factor m_p/(32 pi) A^2 (C ~ k^2); k = (1e16/M)^2"""
    G = {}
    G["e+pi0"] = ps(MPI) * W["pi0"] ** 2 * ((k1 + VUD ** 2 * k2) ** 2 + (k1 * (1 + VUD ** 2)) ** 2)
    G["n->e+pi-"] = 2 * G["e+pi0"]
    G["nubar pi+"] = ps(MPI) * W["pip"] ** 2 * VUD ** 2 * (k1 + k2) ** 2
    G["nubar K+"] = ps(MK) * ((W["Kp_usd"] * VUD * k1) ** 2 + (W["Kp_uds"] * VUS * k1) ** 2)
    G["K0 e+"] = ps(MK) * W["K0"] ** 2 * (VUS * VUD) ** 2 * (k1 ** 2 + k2 ** 2)
    return G


ch = G3["channels"]
rat_lat, rat_chi = {}, {}
for mxp in (1.0, 1.1, 3.0, 1e9):
    Gl = lat_rates(1.0, (1 / mxp) ** 2); tc = ch(1e16, 1e16 * mxp)
    rat_lat[str(mxp)] = {c: Gl["e+pi0"] / Gl[c] for c in Gl}; rat_chi[str(mxp)] = {c: tc[c] / tc["e+pi0"] for c in tc}
print("(2) lifetime ratios tau(channel)/tau(e+pi0), lattice vs chiral Lagrangian, at M_X'/M_X = 1.1:")
for c in rat_lat["1.1"]:
    print(f"      {c:10s}: lattice {rat_lat['1.1'][c]:8.2f}   chiral {rat_chi['1.1'][c]:8.2f}")
# absolute e+pi0 from the lattice (SU(5) limit, k2 = 0)
g2c = 4 * math.pi / aGinv; MX = 1e16
C1 = g2c / MX ** 2 * (1 + VUD ** 2); C2 = g2c / MX ** 2
hbar_yr = 6.582e-25 / 3.156e7
tau_lat = {}
for AS in (1.3, 1.5):
    A2 = (1.25 * AS) ** 2
    Gam = MP / (32 * math.pi) * ps(MPI) * A2 * W["pi0"] ** 2 * (C1 ** 2 + C2 ** 2)
    tau_lat[str(AS)] = hbar_yr / Gam
NORM_OLD = 1.6e34 * (aGinv / 25) ** 2; NORM_REV = 1.0e35 * (aGinv / 25) ** 2      # review gives 1e35 at alpha_G^-1 ~ 25 (assumed)
print(f"(2) tau(e+pi0) at M_X = 1e16, alpha_G^-1 = {aGinv}: old formula {NORM_OLD:.2e}; review 2202.01404 {NORM_REV:.2e}; "
      f"direct lattice {tau_lat['1.5']:.2e}-{tau_lat['1.3']:.2e} yr  -> correction factor {NORM_REV / NORM_OLD:.2f} (adopted) to {tau_lat['1.3'] / NORM_OLD:.0f}")
FAC = NORM_REV / NORM_OLD
res["lattice"] = dict(W0=W, ratio_lattice=rat_lat, ratio_chiral=rat_chi, tau_epi0_1e16=dict(old=NORM_OLD, review=NORM_REV, lattice=tau_lat),
                      correction_factor_adopted=FAC, correction_factor_lattice=[tau_lat["1.5"] / NORM_OLD, tau_lat["1.3"] / NORM_OLD],
                      sources=dict(W0="arXiv:2111.01608 Table 8 (continuum)", review="arXiv:2202.01404", formula="arXiv:2111.01608 eq. 2"))

# ---- erratum recount: 12902 E6 650+78 and the 12903 SO(10) channel table, with tau x FAC and lattice ratios
e6 = json.load(open(os.path.join(ROOT, "data", "toe_pass12902_e6.json")))
LIM = G3["LIM"]
def find_taus(d):
    out = []
    if isinstance(d, dict):
        for k, v in d.items():
            if k in ("tau_p", "tau", "tau_yr") and isinstance(v, (int, float)): out.append(v)
            else: out += find_taus(v)
    elif isinstance(d, list):
        for v in d: out += find_taus(v)
    return out
taus = np.array([r_['tau_p'] for r_ in e6['rows'] if r_.get('tau_p')])
print(f"(2) erratum, E6 650+78 (Pass 12902): {len(taus)} vacuum lifetimes; below Super-K 2.4e34 before {np.sum(taus < 2.4e34)}, after x{FAC:.2f}: "
      f"{np.sum(taus * FAC < 2.4e34)}, after the lattice factor: {np.sum(taus * tau_lat['1.3'] / NORM_OLD < 2.4e34)}")
c03 = ref["channels"]["by_channel"]
newmin = {c: c03[c]["min_with_unification"] * FAC * (rat_lat["1.1"][c] / rat_chi["1.1"][c]) for c in c03}
print(f"(2) erratum, SO(10) hybrid shortest lifetimes among unifying vacua (Pass 12903 x {FAC:.2f}, lattice channel ratios): "
      + ", ".join(f"{c} {v:.1e}" for c, v in newmin.items()))
res["erratum"] = dict(e6_650_78=dict(n=int(len(taus)), below_SK_before=int(np.sum(taus < 2.4e34)), below_SK_after=int(np.sum(taus * FAC < 2.4e34))),
                      so10_min_unifying=newmin, pass12902_tau_min_old=json.load(open(os.path.join(ROOT, "data", "toe_pass12902_so10.json")))["scan"]["tau_min_with_abs_delta_lt_0p5"],
                      frac_excluded_all_old=ref["channels"]["by_channel"]["e+pi0"]["frac_excluded"])

# ---- (3) JUNO-ready ordering factor for A
lp = json.load(open(os.path.join(ROOT, "data", "toe_pass12902_lepto.json")))
sNO = lp["success"]["NO (m1 = 0)|Lambda = f_a"]; sIO = lp["success"]["IO (m3 = 0)|Lambda = f_a"]; pIO = sIO / (sIO + sNO)
KNO, KIO = (1 - pIO) / 0.5, pIO / 0.5
ev = json.load(open(os.path.join(ROOT, "data", "toe_pass12903_evidence.json")))
A0 = (0.030, 0.043)
print(f"(3) A after a decisive JUNO result: normal ordering K = {KNO:.3f} -> A {A0[0] * KNO:.4f}-{A0[1] * KNO:.4f}; inverted K = {KIO:.3f} -> "
      f"A {A0[0] * KIO:.4f}-{A0[1] * KIO:.4f} (and then m_bb 22-48 meV must appear at LEGEND-1000/nEXO)")
res["A_juno"] = dict(P_IO=pIO, K_NO=KNO, K_IO=KIO, A_if_NO=[A0[0] * KNO, A0[1] * KNO], A_if_IO=[A0[0] * KIO, A0[1] * KIO])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12904_hybrid.json"), "w"), indent=1, default=float)
print(f"wrote data/toe_pass12904_hybrid.json ({time.time() - T0:.0f} s)")
