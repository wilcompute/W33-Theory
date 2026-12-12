"""Pass 12909 (Claude track).
 (1) Bulk 54 vs Goldstone protection (tests the Pass 12908 sketch). Any orbifold that splits doublets from triplets breaks SO(10) (here to
     Pati-Salam by P'), so a bulk 54 hypermultiplet with its PS-singlet zero mode has the (6,2,2) block odd under P': KK masses (2n+1)/R only.
     Exchange of those modes between brane couplings lambda tr(Sigma^2 S) gives W_eff = -(lambda^2/2) sum_n [P_622 (Sigma^2)]^2 / M_n, which is
     not SO(10)-invariant. Around Sigma0 = a T_BL the fluctuation along the uneaten Q-type pseudo-Goldstone has a (6,2,2) projection of
     Sigma0 dSigma + dSigma Sigma0 (computed with the Pass 12902 bases), giving m_Q = lambda^2 a^2 |P_622(...)|^2 R sum_n 1/(2n+1).
 (2) A's ledger re-audit: |d log10 mu0 / dM_t| at M_t = 172.80 (Pass 12707: 1.564 at 172.57; ledger used 1.47); baryogenesis parity (A's
     leptogenesis success fraction vs B' mesogenesis: fraction of a log prior A_CP in [1e-3, 1], BR in [1e-9, 1e-4] with A_CP BR >= the
     required 0.5-1.4e-7 (m_Phi = 11 GeV, Pass 12709)).
 (3) A vs B' in the 2030s-40s: odds now and after each outcome (null results scale a model by 1 - probed fraction; fractions from Passes
     12723-12728 and the status page).
 (4) Final hybrid number: m_t factor 0.0536 (Pass 12908), axion DM factor 0.0226 (Pass 12907), F for the cutoff-induced kappa.
usage: py -3 analysis/toe_pass12909_round.py   (~1 min)"""
import json, math, os, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T0 = time.time(); res = {}
# ---- (1)
src = open(os.path.join(HERE, "toe_pass12902_so10.py"), encoding="utf-8").read()
src = src[:src.index("# ---- (a) Pass 12717 point")]
G2 = {"__file__": os.path.join(HERE, "toe_pass12902_so10.py"), "__name__": "p12902"}
exec(compile(src, "toe_pass12902_head", "exec"), G2)
A45, S54, TBL, vacuum, hessian, comm, Cas = (G2[k] for k in ("A45", "S54", "TBL", "vacuum", "hessian", "comm", "Cas"))
# the (6,2,2) block of a symmetric 10x10 matrix: off-diagonal between coordinates {x1,x2,x3,y1,y2,y3} (colour 6) and {x4,x5,y4,y5} (4)
idx6 = [0, 1, 2, 5, 6, 7]; idx4 = [3, 4, 8, 9]
def P622(M):
    out = np.zeros_like(M); out[np.ix_(idx6, idx4)] = M[np.ix_(idx6, idx4)]; out[np.ix_(idx4, idx6)] = M[np.ix_(idx4, idx6)]; return out
# check: TBL is block diagonal in this split (colour coordinates only)
assert np.allclose(P622(TBL @ TBL), 0) and np.allclose(TBL[np.ix_(idx4, idx4)], 0)
S0, P0, a = vacuum(1.0, -1.3, 1.0, 0.0)
H, gn = hessian(S0, P0, 1.0, -1.3, 1.0, 0.0)
ev, U = np.linalg.eigh(H); zm = np.abs(ev) < 1e-8 * np.abs(ev).max()
Z = U[:, zm]                                                                # orthonormal zero modes in the 99 (45 + 54)
Y2 = G2["C99"]["Y2"]
# Q-type directions: |Y| = 1/6 (raw Y^2 = 1/36) within the zero-mode space
Qdirs = []
w, V = np.linalg.eigh(Z.T @ Y2 @ Z)
for wi, vi in zip(w, V.T):
    if abs(wi - 1 / 36) < 1e-6: Qdirs.append(Z @ vi)
Qdirs = np.array(Qdirs)
proj = []
for q in Qdirs:
    dS = np.einsum("a,aij->ij", q[:45], A45)                                   # Sigma part of the normalised Goldstone
    M = S0 @ dS + dS @ S0
    proj.append(np.linalg.norm(P622(0.5 * (M + M.T))) / a)
proj = np.array(proj)
print(f"(1) kappa = 0 benchmark vacuum (mu, lam) = (-1.3, 1): {zm.sum()} zero modes; Q-type (|Y| = 1/6) Goldstone directions: {len(Qdirs)}; "
      f"|P_622(Sigma0 dQ + dQ Sigma0)| / a = {proj.min():.3f}-{proj.max():.3f} (nonzero: Q couples linearly to the odd (6,2,2) KK tower)")
assert proj.min() > 0.1
mQ = {}
for LR, lam_eff in ((10, 0.18), (12, 0.16), (14, 0.15)):
    Mc = 1e17 / LR; R = 1 / Mc; aval = 4.1e16
    nmax = int(LR / 2); s_odd = sum(1 / (2 * n + 1) for n in range(nmax + 1))
    m = lam_eff ** 2 * (aval * proj.min()) ** 2 * R * s_odd
    mQ[str(LR)] = dict(M_c=Mc, lambda_eff=lam_eff, sum_odd=s_odd, m_Q=m)
    print(f"(1) Lambda R = {LR}: M_c = {Mc:.1e}, lambda_eff = {lam_eff}: tree-level m_Q ~ {m:.1e} GeV (needs <= 2e3): Goldstone protection lost")
res["bulk54"] = dict(Q_dirs=len(Qdirs), proj=proj.tolist(), m_Q=mQ,
                     verdict="a bulk 54 with PS-odd (6,2,2) breaks the accidental SO(10)_Sigma at tree level: the Q pseudo-Goldstones get GUT-scale masses")

# ---- (2) A audit
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
exec(src, G3)
mu0 = G3["mu0"]
m_lo, m_hi = mu0(172.70), mu0(172.90)
dlog = (math.log10(m_hi) - math.log10(m_lo)) / 0.2
print(f"(2) mu0(172.70) = {m_lo:.3e}, mu0(172.90) = {m_hi:.3e}: |d log10 mu0/dM_t| = {abs(dlog):.3f} (Pass 12707: 1.564 at 172.57; A ledger: 1.47)")
A_old = (0.025, 0.039); A_new = tuple(x * abs(dlog) / 1.47 for x in A_old)
rng = np.random.default_rng(12909); n = 1_000_000
acp = 10 ** rng.uniform(-3, 0, n); br = 10 ** rng.uniform(-9, -4, n)
fB = {lab: float(np.mean(acp * br >= v)) for lab, v in (("0.5e-7", 0.5e-7), ("1.4e-7", 1.4e-7))}
fA = (0.090, 0.123)
print(f"(2) A m_t factor update: A {A_old[0]}-{A_old[1]} -> {A_new[0]:.4f}-{A_new[1]:.4f}. Baryogenesis parity (not in the ledger for either): "
      f"A leptogenesis success {fA[0]}-{fA[1]}; B' mesogenesis prior share {fB['1.4e-7']:.3f}-{fB['0.5e-7']:.3f}")
Bp = (0.0234, 0.0336)
par = dict(A=[A_new[0] * fA[0], A_new[1] * fA[1]], Bprime=[Bp[0] * fB["1.4e-7"], Bp[1] * fB["0.5e-7"]])
print(f"(2) with parity: A {par['A'][0]:.4f}-{par['A'][1]:.4f}, B' {par['Bprime'][0]:.4f}-{par['Bprime'][1]:.4f}")
res["A_audit"] = dict(dlog10mu0_dMt=dlog, A_new=list(A_new), leptogenesis_success=list(fA), mesogenesis_share=fB, parity=par)

# ---- (3) A vs B' outcomes
odds0 = np.mean(A_new) / np.mean(Bp)
scen = [("today", 1, 1), ("Belle II null at 10 ab^-1 (B' probed 26-61%)", 1, (1 - 0.435)), ("haloscopes null to 400 ueV by ~2035 (A probed 60%)", 0.40, 1),
        ("Belle II null at 50 ab^-1 (B' 62-89%)", 1, 1 - 0.755), ("broadband null to 1.5 meV by ~2045 (A 96%)", 0.04, 1),
        ("both nulls by ~2045", 0.04, 1 - 0.755), ("HL-LHC/FCC-hh finds a ~2 TeV top partner", 0.0, 1), ("no top partner below 6 TeV at FCC-hh", 1, 0.0)]
outc = []
for lab, fa, fb in scen:
    o = odds0 * fa / fb if fb > 0 else float("inf")
    outc.append(dict(outcome=lab, A_factor=fa, Bprime_factor=fb, odds_A_to_Bprime=o))
    print(f"(3) {lab:55s}: A:B' = {o:.3g}")
res["A_vs_Bprime"] = dict(odds_today=odds0, outcomes=outc)

# ---- (4) final hybrid number
dm_ax = 0.0226; mt = 0.0536
k = json.load(open(os.path.join(ROOT, "data", "toe_pass12907_kappa.json")))["tolerance"]
F_cut = [k["0.46"]["F_orb"], k["0.15"]["F_orb"]]                              # cutoff-induced kappa ~ 1.6 c flows to the IR value ~0.46
hyb = dict(kappa0_exact=15 * mt * dm_ax * k["0.0"]["F_orb"], kappa_generic=[15 * mt * dm_ax * min(F_cut), 15 * mt * dm_ax * max(F_cut)])
print(f"(4) hybrid (orbifold + axion): kappa = 0 exactly {hyb['kappa0_exact']:.4f}; kappa generic (brane cutoff 1e17 gives ~1.6c, flowing to ~0.46) "
      f"{hyb['kappa_generic'][0]:.4f}-{hyb['kappa_generic'][1]:.4f}")
res["hybrid_final"] = hyb
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12909_round.json"), "w"), indent=1, default=float)
print(f"wrote data/toe_pass12909_round.json ({time.time() - T0:.0f} s)")
