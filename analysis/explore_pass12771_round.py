r"""Pass 12771 round: (3) the E6 d-tensor portal quartic and (5) the flipped-code Wilson ratio against R_pi and the beta-decay Fierz term.
 (3) I_d = Phi-bar^a Phi_b Psi-bar^{cd} Psi_{ed} d_{acg} d^{beg}.  27 x 27bar = 1 + 78 + 650, each once in 351' x 351'bar, so there are exactly
     three independent H-H-S-S portal quartics.  Test: on every multiplicity-one weight state of 351' (Sym^2 27 weights that are not 27bar
     weights), with H a fixed weight state of the 10, the vectors (1, <w_H, mu> (Cartan part of the 78 channel), I_x, I_d) have rank 3, and
     I_d = alpha + beta O78 + gamma I_x exactly.  The 45 cubic monomials have unit magnitude, so the signs do not enter |d|^2 sums.
 (5) Pion: R_pi / R_pi^SM = (1 - (B0/m_e) eps_P^ee)^2 + incoherent terms (Bhattacharya et al. 1110.6448, B0/m_e = 3.6e3 at 1 GeV MSbar),
     R_exp = 1.2327(23)e-4 (PIENU 2015), R_SM = 1.2352(1)e-4 (Cirigliano-Rosell).  Beta: -1.0e-3 < g_S eps_S < 3.2e-3 (90 %, Hardy-Towner
     b_0+ via 1110.6448), g_S = 1.02.  Flipped toy: eps_S / eps_P = 14 / 2 = 7.
usage: py -3 analysis/explore_pass12771_round.py"""
import json, math, os, sys, itertools, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12770_round.py"), encoding="utf-8").read()
head = src.split("# ---------------------------------------------------------------- (1)")[0]
sec2 = "#" + src.split("# ---------------------------------------------------------------- (2)")[1].split("# ---------------------------------------------------------------- (3)")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12770_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(head + "\n" + sec2, G)
w27, Hidx, pairs, bar27, key, Pnon, Yof, T3 = (G[k] for k in ("w27", "Hidx", "pairs", "bar27", "key", "Pnon", "Yof", "T3"))
out = {}
# ---------------------------------------------------------------- (3) d-tensor portal
triads = [t for t in itertools.combinations(range(27), 3) if np.allclose(w27[t[0]] + w27[t[1]] + w27[t[2]], 0)]
Lk = np.zeros((27, 27))
for a, b, c in triads:
    for x, y in ((a, b), (a, c), (b, c)):
        Lk[x, y] = Lk[y, x] = 1
print(f"(3) cubic invariant: {len(triads)} triads (E6 27^3 singlet has 45 monomials)", flush=True)


def Ix(h, a, b):
    return 1.0 if a == b == h else (0.5 if h in (a, b) else 0.0)


def Id(h, a, b):
    return Lk[h, a] if a == b else 0.5 * (Lk[h, a] + Lk[h, b])


h = Hidx[0]; M = []
for k_, prs in pairs.items():
    if len(prs) == 1 and k_ not in bar27:
        a, b = prs[0]; mu = np.array(k_)
        M.append([1.0, float(w27[h] @ mu), Ix(h, a, b), Id(h, a, b)])
M = np.array(M)
rk3 = np.linalg.matrix_rank(M[:, :3], tol=1e-5); rk4 = np.linalg.matrix_rank(M, tol=1e-5)
coef, resid, *_ = np.linalg.lstsq(M[:, :3], M[:, 3], rcond=None)
maxres = float(np.max(np.abs(M[:, :3] @ coef - M[:, 3])))
# U(1) normalisation check: rescale the U(1) coordinate and see whether the rank stays 3
alt = []
for scale in (0.5, 2.0):
    Ms = M.copy()
    for n, (k_, prs) in enumerate([(k_, p) for k_, p in pairs.items() if len(p) == 1 and k_ not in bar27]):
        mu = np.array(k_); wh = w27[h].copy(); wh5 = wh[5]; mu5 = mu[5]
        Ms[n, 1] = float(wh[:5] @ mu[:5] + scale * wh5 * mu5)
    alt.append(dict(u1_scale=scale, rank=int(np.linalg.matrix_rank(Ms, tol=1e-5))))
# (3,2,1/6) classes
cls = {}
for k_, prs in pairs.items():
    mu = np.array(k_)
    if not (abs(Yof(mu) - 1 / 6) < 1e-9 and abs(abs(T3(mu)) - 0.5) < 1e-9):
        continue
    o78 = round(float((Pnon @ w27[Hidx[0]]) @ (Pnon @ mu)), 4)
    for (a, b) in prs:
        cls.setdefault(str(o78), []).append(float(np.mean([Id(hh, a, b) for hh in Hidx])))
cls = {k: sorted(set(round(x, 4) for x in v)) for k, v in cls.items()}
out["e6_d_tensor"] = dict(triads=len(triads), states_tested=len(M), rank_1_O78_Ix=int(rk3), rank_with_Id=int(rk4),
                          Id_equals=dict(alpha=float(coef[0]), beta_O78=float(coef[1]), gamma_Ix=float(coef[2])), max_residual=maxres,
                          u1_rescaling_test=alt, Id_on_321_classes=cls,
                          verdict="I_d is not a new direction: on all multiplicity-one 351' weight states it equals alpha + beta O78 + gamma I_x exactly "
                                  "(three independent portal quartics, as 27 x 27bar = 1 + 78 + 650 requires); the one-sigma band "
                                  "|2 lambda_78 + lambda_x/4| <= 0.04 is the complete constraint on the (lambda_1, lambda_78, lambda_x) space")
print(f"(3) states {len(M)}: rank(1, O78, Ix) = {rk3}, rank with Id = {rk4}; I_d = {coef[0]:+.4f} {coef[1]:+.4f} O78 {coef[2]:+.4f} Ix "
      f"(max residual {maxres:.1e}); U(1)-rescaled ranks {alt}; I_d on (3,2,1/6) classes {cls}", flush=True)
# ---------------------------------------------------------------- (5) flipped ratio vs pion and beta decay
Rexp, sRexp, Rsm, sRsm = 1.2327e-4, 0.0023e-4, 1.2352e-4, 0.0001e-4
r = Rexp / Rsm; sr = r * math.hypot(sRexp / Rexp, sRsm / Rsm); enh = 3.6e3; z = 1.645
lo, hi = r - z * sr, r + z * sr
epsP_int = sorted(((1 - math.sqrt(hi)) / enh, (1 - math.sqrt(lo)) / enh))
epsP_mirror = sorted(((1 + math.sqrt(lo)) / enh, (1 + math.sqrt(hi)) / enh))
gS = 1.02; epsS_beta = (-1.0e-3 / gS, 3.2e-3 / gS)
ratio = 7.0
epsS_from_pion = [ratio * x for x in epsP_int]
# reach in Lambda / sqrt(c0) with eps_P = c0 v^2 / Lambda^2 (combination coefficient 2 in units of c0, eps ~ v^2 C / (2 Lambda^2))
v = 246.22
lam_pion = v / math.sqrt(max(abs(epsP_int[0]), abs(epsP_int[1]))) / 1e3
lam_beta = v / math.sqrt(max(abs(epsS_beta[0]), abs(epsS_beta[1])) / ratio) / 1e3
out["flipped_vs_data"] = dict(R_ratio=[r, sr], epsP_ee_90=epsP_int, epsP_ee_mirror_90=epsP_mirror, epsS_beta_90=list(epsS_beta),
                              epsS_implied_by_pion=epsS_from_pion, reach_TeV_over_sqrt_c0=dict(pion=lam_pion, beta=lam_beta),
                              correction="Pass 12770 used |eps_P| < 2.8e-4, which is the wrong-flavour (incoherent) bound; O_lequ and O_ledq contain the "
                                         "left-handed neutrino and interfere with the SM, so eps_P^ee is confined to a ~1e-6 window (or a fine-tuned "
                                         "mirror shell at 2 m_e/B0). The pion then dominates the beta-decay scalar probe by ~1000 in eps_S even after the 7x "
                                         "suppression of eps_P. O_LNLe is purely leptonic: probed by muon decay, not by pions.")
print(f"(5) R_pi/R_SM = {r:.5f}({sr:.5f}); eps_P^ee 90% in [{epsP_int[0]:.2e}, {epsP_int[1]:.2e}] (mirror shell [{epsP_mirror[0]:.4e}, {epsP_mirror[1]:.4e}]); "
      f"flipped eps_S = 7 eps_P in [{epsS_from_pion[0]:.1e}, {epsS_from_pion[1]:.1e}] vs beta [{epsS_beta[0]:.1e}, {epsS_beta[1]:.1e}]; "
      f"reach Lambda/sqrt(c0): pion {lam_pion:.0f} TeV, beta {lam_beta:.0f} TeV", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12771_round.json"), "w"), indent=1)
