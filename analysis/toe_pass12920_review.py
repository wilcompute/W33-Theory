"""Pass 12920 (Claude track): cross-track checks of the parallel Pass 12893-12896 series.
 (1) SUSY-scale window (Passes 12895d/12896c: m_S >~ 1e11 one loop, >~ 1e13 two loops, SM below m_S): high-scale SUSY matching needs
     lambda_SM(m_S) = (g^2 + g'^2)/8 cos^2(2 beta) + Delta_lambda_stop, Delta = 3 y_t^4/(8 pi^2) (x - x^2/12), x = X_t^2/m_S^2.
     The tree term is >= 0, so lambda_SM(m_S) < 0 (m_S above the quartic zero mu0) needs x > 12. Computed: lambda_SM(m_S) for m_S = 1e10..1e14
     (Pass 12685 RGEs, M_t = 172.80 and 172.56, alpha_s = 0.1180), and the minimal x (tan beta = 1). x >~ 6-8 is usually charge/colour
     breaking (CCB) unsafe; x > 12 is beyond any standard stability bound.
 (2) Proton lifetime (Pass 12893c): their width m_p/(32 pi f_pi^2) alpha_H^2 A_R^2 (1+D+F)^2 (g^2/M^2)^2 [(1+V^2)^2 + 1] vs the convention used in
     Passes 12903-12905: m_p/(32 pi) (1 - m_pi^2/m_p^2)^2 A^2 W0^2 (g^2/M^2)^2 [...] with the lattice W0(pi0) = 0.159/sqrt2 GeV^2
     (arXiv:2111.01608) and A = A_L A_S. Ratio of the two widths at their inputs.
usage: py -3 analysis/toe_pass12920_review.py   (~1 min)"""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
exec(src, G3)
run = G3["G85"]["run"]
rows = []
for Mt in (172.80, 172.56):
    sol, Mt0 = run(Mt, a3=0.1180)
    for l10 in (10, 11, 12, 13, 14):
        t = math.log(10 ** l10 / Mt0); gY, g2, g3, yt, lam = sol.sol(t)[:5]
        need = lam                                                       # tan beta = 1: tree term 0
        k = 3 * yt ** 4 / (8 * math.pi ** 2)
        # solve k (x - x^2/12) = need for the smallest x >= 0 (need < 0 -> x > 12)
        if need >= 0:
            x = None if need > k * 3 else 6 - math.sqrt(max(0.0, 36 - 12 * need / k))
        else:
            x = 6 + math.sqrt(36 - 12 * need / k)
        rows.append(dict(Mt=Mt, log10_mS=l10, lam_SM=float(lam), yt=float(yt), x_min=x))
        print(f"M_t = {Mt}: m_S = 1e{l10}: lambda_SM = {lam:+.4f}, y_t = {yt:.3f} -> stop mixing x = X_t^2/m_S^2 needed: {x if x is None else round(x, 1)}")
res["susy_window"] = dict(rows=rows, note="tan beta = 1 (tree term 0); x > 12 needed whenever lambda_SM(m_S) < 0; CCB-safe region x <~ 6-8")
# (2)
mp, mpi, fpi, DF, Vud = 0.9383, 0.13498, 0.1304, 1.267, 0.974
aH, AR = 0.0144, 2.5
theirs = mp / (32 * math.pi * fpi ** 2) * aH ** 2 * AR ** 2 * (1 + DF) ** 2
W0 = 0.159 / math.sqrt(2); A = 1.25 * 2.5
ours = mp / (32 * math.pi) * (1 - mpi ** 2 / mp ** 2) ** 2 * A ** 2 * W0 ** 2
nath = mp / (64 * math.pi * fpi ** 2) * aH ** 2 * AR ** 2 * (1 + DF) ** 2    # Nath-Fileviez Perez (hep-ph/0601023 eq. 32) with c = g^2/(2 M^2)
print(f"(2) width ratio theirs / lattice-convention = {theirs / ours:.2f} (theirs / Nath-Fileviez Perez with the same alpha_H = {theirs / nath:.1f}); "
      f"their tau 1.2e35 yr -> ~{1.2e35 * theirs / ours:.1e} yr with the lattice W0")
res["proton"] = dict(ratio_theirs_over_lattice=theirs / ours, ratio_theirs_over_NathFP=theirs / nath, tau_theirs=1.2e35, tau_rescaled=1.2e35 * theirs / ours,
                     chiral_W0=aH * (1 + DF) / (math.sqrt(2) * fpi), lattice_W0=W0)
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12920_review.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12920_review.json")
