"""Pass 12905 (Claude track): pseudo-Goldstone hybrid, (1) perturbativity of the 45 + 54 couplings up to M_Pl, (2) the orbifold doublet-triplet
 threshold on top of the 4D heavy spectrum, (3) a computed short-distance factor A_S and a lattice proton-decay band, (4) updated unification factor.
 Inputs: Pass 12904 cubic tensors (exec of toe_pass12904_hybrid.py up to thr_yuk) and its 600 vacua with two-loop (gauge + Yukawa) delta;
 Pass 12902's 400 stored vacua (lam, kap, delta, M_X, M_X').
 (1) One-loop SUSY RGEs above the heavy scale (Martin-Vaughn): gamma_R = (1/16 pi^2) [p_R/2 - 2 g^2 C(R)], C(45) = 8, C(54) = 10,
     p_R = sum_pq Y_ipq Y_ipq per component of R (from the tensors: p45 = a45 lam^2, p54 = a54 lam^2 + b54 kap^2; no cross term);
     beta_lam = lam (2 gamma45 + gamma54), beta_kap = 3 kap gamma54; SO(10) b = -24 + T(45) + T(54) + T(16 + 16bar) + 3 T(16) + T(10) = +7.
     Run from M_heavy = 4.1e16 to M_Pl = 2.4e18 (ln = 4.07). Non-perturbative: a pole before M_Pl, or max gamma > 1/2 (loop factor O(1)).
 (2) Orbifold DT threshold (Passes 12729-12731, Contino-Pilo-Rattazzi-Trincherini): delta -> delta - (6/7) ln(Lambda R)/(2 pi),
     window Lambda R ~ 10-14 (Goldstone protection needs Lambda R >= 9.8). Assumes the 45 + 54 + 16 + 16bar sector lives where SO(10) is intact
     and the bulk only splits the Higgs multiplets (model-dependent).
 (3) A_S = exp( sum_i int gamma_i alpha_i / 4 pi d ln mu ) from M_Z to M_X, one-loop running: SM + vectorlike Q + U (Dirac, 1.74 TeV) up to
     M_SS = 8.4e9, MSSM + Q + U chiral pairs above; gamma_SM = (11/10 | 23/10, 9/2, 4) (reproduces the SM exponents 2/7, 27/38, -11/82),
     gamma_SUSY = (11/15 | 23/15, 3, 8/3) (exponents 4/9, -3/2, -1/18 of the MSSM literature); the 23/.. value for the e^c-type operator.
     A_L = 1.25. Lattice W0(pi0) = 0.159/sqrt2 GeV^2 with its errors (15, 20, 25)e-3 in quadrature (arXiv:2111.01608).
     Width m_p/(32 pi)(1 - m_pi^2/m_p^2)^2 A_L^2 W0^2 (A_ec^2 C_ec^2 + A_e^2 C_e^2), C_ec = g^2 (1 + Vud^2)/M_X^2, C_e = g^2 (1/M_X^2 + Vud^2/M_X'^2).
usage: py -3 analysis/toe_pass12905_hybrid.py   (~20 s)"""
import json, math, os, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "toe_pass12904_hybrid.py"), encoding="utf-8").read()
src = src[:src.index("def thr_yuk")]
G4 = {"__file__": os.path.join(HERE, "toe_pass12904_hybrid.py"), "__name__": "p12904"}
exec(compile(src, "toe_pass12904_hybrid_head", "exec"), G4)
YL, YK = G4["YL"], G4["YK"]; T0 = time.time(); res = {}
PL = np.einsum("ipq,jpq->ij", YL, YL); PK = np.einsum("ipq,jpq->ij", YK, YK); PX = np.einsum("ipq,jpq->ij", YL, YK)
a45 = float(np.mean(np.diag(PL)[:45])); a54 = float(np.mean(np.diag(PL)[45:])); b54 = float(np.mean(np.diag(PK)[45:]))
assert np.allclose(np.diag(PL)[:45], a45) and np.allclose(np.diag(PL)[45:], a54) and np.allclose(np.diag(PK)[45:], b54) and np.allclose(np.diag(PK)[:45], 0)
assert np.max(np.abs(PX)) < 1e-12 and np.allclose(PL - np.diag(np.diag(PL)), 0, atol=1e-10)
print(f"(1) p45 = {a45:.4f} lam^2, p54 = {a54:.4f} lam^2 + {b54:.4f} kap^2 (per component; SO(10)-invariant: constant on each irrep, no cross term)")
res["p_coeffs"] = dict(a45=a45, a54=a54, b54=b54)
aGinv = 23.16; bG = -24 + 8 + 12 + 4 + 6 + 1; tmax = math.log(2.4e18 / 4.1e16)


def run_up(lam, kap, n=400, tm=None):
    """returns (pole_before_cutoff, max gamma, couplings at the cutoff); cutoff M_Pl by default"""
    t, dt = 0.0, (tm or tmax) / n; l, k = lam, kap; gmax = 0.0
    for _ in range(n):
        for _sub in range(4):
            g2 = 4 * math.pi / (aGinv - bG * t / (2 * math.pi))
            g45 = (0.5 * a45 * l * l - 2 * g2 * 8) / (16 * math.pi ** 2); g54 = (0.5 * (a54 * l * l + b54 * k * k) - 2 * g2 * 10) / (16 * math.pi ** 2)
            gmax = max(gmax, g45, g54)
            if gmax > 5 or abs(l) > 1e3 or abs(k) > 1e3: return True, gmax, (l, k)
            l, k = l + dt / 4 * l * (2 * g45 + g54), k + dt / 4 * 3 * k * g54
            t += dt / 4
    return False, gmax, (l, k)


h4 = json.load(open(os.path.join(ROOT, "data", "toe_pass12904_hybrid.json")))
rows = h4["yukawa_two_loop"]["rows"]
for o in rows:
    pole, gm, lk = run_up(o["lam"], o["kap"])
    o.update(pole=pole, gmax=gm, pert=(not pole) and gm < 0.5)
    pole10, gm10, _ = run_up(o["lam"], o["kap"], tm=math.log(10)); o["pert10"] = (not pole10) and gm10 < 0.5
# largest kappa (lam = 0.3) perturbative to M_Pl and to 10 M_heavy
from scipy.optimize import brentq
kc = {lab: brentq(lambda k_: (run_up(0.3, k_, tm=tm)[1] if not run_up(0.3, k_, tm=tm)[0] else 5) - 0.5, 0.01, 3.0) for lab, tm in (("M_Pl", tmax), ("10 M_heavy", math.log(10)))}
lc = {lab: brentq(lambda l_: (run_up(l_, 0.1, tm=tm)[1] if not run_up(l_, 0.1, tm=tm)[0] else 5) - 0.5, 0.01, 5.0) for lab, tm in (("M_Pl", tmax), ("10 M_heavy", math.log(10)))}
print(f"(1) perturbativity limits (max gamma < 1/2 up to the cutoff): kap < {kc['M_Pl']:.2f} (M_Pl) / {kc['10 M_heavy']:.2f} (10 M_heavy); lam < {lc['M_Pl']:.2f} / {lc['10 M_heavy']:.2f}")
res["limits"] = dict(kap=kc, lam=lc)
# simple bound on a single coupling at the heavy scale
for k_ in (0.5, 1.0, 1.5, 2.0, 3.0):
    print(f"(1) kap = {k_} (lam = 0.3): pole before M_Pl {run_up(0.3, k_)[0]}, max gamma {run_up(0.3, k_)[1]:.2f};  lam = {k_} (kap = 0.3): "
          f"{run_up(k_, 0.3)[0]}, {run_up(k_, 0.3)[1]:.2f}")
P = np.array([o["pert"] for o in rows]); dl = np.array([o["yl"] for o in rows]); dh = np.array([o["yh"] for o in rows]); g2l = np.array([o["gauge2"] for o in rows])
print(f"(1) of the 600 vacua, perturbative up to M_Pl (no pole, max gamma < 1/2): {P.sum()} ({P.mean():.0%}); |delta| < 0.5 among them: "
      f"{np.mean(np.abs(dl[P]) < 0.5):.0%} / {np.mean(np.abs(dh[P]) < 0.5):.0%} (Goldstones light / heavy); non-perturbative: {np.mean(np.abs(dl[~P]) < 0.5):.0%}")
P10 = np.array([o["pert10"] for o in rows])
print(f"(1) perturbative only up to 10 M_heavy: {P10.sum()} ({P10.mean():.0%}); |delta| < 0.5 among them: {np.mean(np.abs(dl[P10]) < 0.5):.0%} / {np.mean(np.abs(dh[P10]) < 0.5):.0%}")
res["perturbativity_10"] = dict(n_pert=int(P10.sum()), frac_ok=[float(np.mean(np.abs(dl[P10]) < 0.5)), float(np.mean(np.abs(dh[P10]) < 0.5))])
res["perturbativity"] = dict(n=len(rows), n_pert=int(P.sum()), frac_ok_pert=[float(np.mean(np.abs(dl[P]) < 0.5)), float(np.mean(np.abs(dh[P]) < 0.5))],
                             frac_ok_nonpert=float(np.mean(np.abs(dl[~P]) < 0.5)), lam_max_pert=float(max(o["lam"] for o in rows if o["pert"])),
                             kap_max_pert=float(max(abs(o["kap"]) for o in rows if o["pert"])))

# ---- (2) orbifold threshold
orb = {}
for LR in (1.0, 6.7, 10, 12, 14, 30, 100):
    sh = -(6 / 7) * math.log(LR) / (2 * math.pi)
    fl = float(np.mean(np.abs(dl[P] + sh) < 0.5)); fh = float(np.mean(np.abs(dh[P] + sh) < 0.5))
    orb[str(LR)] = dict(shift=sh, frac=[fl, fh])
    print(f"(2) Lambda R = {LR:5}: orbifold shift {sh:+.3f}; perturbative vacua with |delta| < 0.5: {fl:.0%} / {fh:.0%}")
med = float(np.median(dl[P]))
print(f"(2) median delta of the perturbative 4D vacua {med:+.2f}: the orbifold threshold (always negative) moves them AWAY from zero")
res["orbifold"] = dict(by_LambdaR=orb, median_delta_pert=med)

# ---- (3) A_S and the lattice band
aMZ = np.array([59.0, 29.6, 8.47]); MZ, MVL, MSS = 91.19, 1740.0, 8.4e9
bSM = np.array([41 / 10, -19 / 6, -7.0]); dQU_D = np.array([1.2, 2.0, 2.0]); bMSSM = np.array([33 / 5, 1.0, -3.0]); dQU_C = np.array([1.8, 3.0, 3.0])
GSM = {"ec": np.array([23 / 10, 9 / 2, 4.0]), "e": np.array([11 / 10, 9 / 2, 4.0])}
GSU = {"ec": np.array([23 / 15, 3.0, 8 / 3]), "e": np.array([11 / 15, 3.0, 8 / 3])}


def AS(MX, susy_gamma=True, n=4000):
    lnA = {"ec": 0.0, "e": 0.0}; ainv = aMZ.copy(); t0, t1 = math.log(MZ), math.log(MX); dt = (t1 - t0) / n; t = t0
    for _ in range(n):
        mu = math.exp(t)
        b = bSM + (dQU_D if mu > MVL else 0) if mu < MSS else bMSSM + dQU_C
        gam = GSM if (mu < MSS or not susy_gamma) else GSU
        al = 1 / ainv
        for kk in lnA: lnA[kk] += float(gam[kk] @ al) / (4 * math.pi) * dt
        ainv = ainv - b / (2 * math.pi) * dt; t += dt
    return {k: math.exp(v) for k, v in lnA.items()}, 1 / ainv


# control: pure SM running reproduces the textbook SM exponents
A_sm = {}
ainv = aMZ.copy(); MXc = 1e15
for kk in ("ec", "e"):
    al_hi = 1 / (aMZ - bSM / (2 * math.pi) * math.log(MXc / MZ))
    A_sm[kk] = float(np.prod((1 / aMZ / al_hi) ** (GSM[kk] / (-2 * bSM))))
lnA = {"ec": 0.0, "e": 0.0}; ain = aMZ.copy(); t0, t1 = math.log(MZ), math.log(MXc); dt = (t1 - t0) / 4000
for _ in range(4000):
    for kk in lnA: lnA[kk] += float(GSM[kk] @ (1 / ain)) / (4 * math.pi) * dt
    ain = ain - bSM / (2 * math.pi) * dt
print(f"(3) control, SM only to 1e15: closed form A_S = {A_sm['ec']:.4f}/{A_sm['e']:.4f}, integral {math.exp(lnA['ec']):.4f}/{math.exp(lnA['e']):.4f}")
assert abs(math.exp(lnA["ec"]) / A_sm["ec"] - 1) < 1e-3
Ahy, ai_hi = AS(4.1e16)
Ahy_smg, _ = AS(4.1e16, susy_gamma=False)
print(f"(3) hybrid A_S at M_X = 4.1e16: e^c-type {Ahy['ec']:.3f}, e-type {Ahy['e']:.3f} (SM anomalous dims throughout: {Ahy_smg['ec']:.3f}/{Ahy_smg['e']:.3f}); "
      f"alpha^-1 at M_X {np.round(1 / ai_hi, 2)}")
W0, dW = 0.159 / math.sqrt(2), math.sqrt(0.015 ** 2 + 0.020 ** 2 + 0.025 ** 2) / math.sqrt(2)
MP, MPI, VUD = 0.93827, 0.13498, 0.9737; AL = 1.25; hbar_yr = 6.582e-25 / 3.156e7


def tau_lat(MX, MXp, ainvG=23.16, W=W0, A=None):
    A = A or AS(MX)[0]; g2 = 4 * math.pi / ainvG
    Cec = g2 * (1 + VUD ** 2) / MX ** 2; Ce = g2 * (1 / MX ** 2 + VUD ** 2 / MXp ** 2)
    Gam = MP / (32 * math.pi) * (1 - MPI ** 2 / MP ** 2) ** 2 * AL ** 2 * W ** 2 * ((A["ec"] * Cec) ** 2 + (A["e"] * Ce) ** 2)
    return hbar_yr / Gam


t16 = tau_lat(1e16, 1e30); print(f"(3) tau(e+pi0), SU(5) limit, M_X = 1e16: {t16:.2e} yr (review 2202.01404: 1e35 at alpha_G^-1 ~ 25; Pass 12904 adopted 8.6e34)")
p2 = json.load(open(os.path.join(ROOT, "data", "toe_pass12902_so10.json")))["scan"]["rows"]
Acache = {}
def Aat(MX):
    k = round(math.log10(MX), 2)
    if k not in Acache: Acache[k] = AS(10 ** k, n=1500)[0]
    return Acache[k]
taus = []
for o in p2:
    A = Aat(o["MX"]); t = tau_lat(o["MX"], o["MXp"] or 1e30, A=A)
    taus.append((t, o["delta"], max(abs(o["lam"]), abs(o["kap"]))))
taus = np.array(taus); ok = np.abs(taus[:, 1]) < 0.5; okp = ok & (taus[:, 2] <= 1.0)
band = lambda t: (t * (W0 / (W0 + dW)) ** 2, t * (W0 / (W0 - dW)) ** 2)
tmin, tminp = taus[ok, 0].min(), taus[okp, 0].min()
print(f"(3) Pass 12902 vacua (400): shortest tau(e+pi0) among unifying {tmin:.2e} yr (band from W0 errors {band(tmin)[0]:.1e}-{band(tmin)[1]:.1e}); "
      f"with couplings <= 1: {tminp:.2e}; median {np.median(taus[:, 0]):.1e}; below Super-K 2.4e34: {np.mean(taus[:, 0] < 2.4e34):.1%}; "
      f"inside Hyper-K 7.8e34: {np.mean(taus[:, 0] < 7.8e34):.1%}")
res["proton"] = dict(A_S_hybrid=Ahy, A_S_SM_gammas=Ahy_smg, A_L=AL, W0=W0, dW0=dW, tau_SU5_1e16=t16, tau_min_unifying=tmin, tau_min_unifying_band=band(tmin),
                     tau_min_unifying_pert=tminp, tau_median=float(np.median(taus[:, 0])), frac_below_SK=float(np.mean(taus[:, 0] < 2.4e34)),
                     frac_inside_HK=float(np.mean(taus[:, 0] < 7.8e34)), control_SM=A_sm)

# ---- (4) unification factor F (sigma 0.3) with the perturbative restriction, with and without the orbifold window
lim_ok = 1.0                                                              # all Super-K limits pass for unifying vacua after the erratum (Pass 12904)
F = {}
for lab, dd in (("4D, perturbative, Goldstones light", dl[P]), ("4D, perturbative, Goldstones heavy", dh[P])):
    F[lab] = float(np.mean(np.exp(-dd ** 2 / 0.18)))
    for LR in (10, 14):
        F[f"{lab} + orbifold LambdaR={LR}"] = float(np.mean(np.exp(-(dd - (6 / 7) * math.log(LR) / (2 * math.pi)) ** 2 / 0.18)))
print("(4) unification factor F(sigma = 0.3): " + "; ".join(f"{k}: {v:.3f}" for k, v in F.items()))
for lab, dd in (("4D, perturbative to 10 M_heavy", dl[P10]),):
    F[lab] = float(np.mean(np.exp(-dd ** 2 / 0.18)))
print(f"(4) F with the 10 M_heavy cutoff: {F['4D, perturbative to 10 M_heavy']:.3f}")
res["F"] = F
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12905_hybrid.json"), "w"), indent=1, default=float)
print(f"wrote data/toe_pass12905_hybrid.json ({time.time() - T0:.0f} s)")
