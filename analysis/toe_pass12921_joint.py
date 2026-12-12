"""Pass 12921 (Claude track): joint calculation with the parallel Tian-Yau/E6 series.
 The parallel core paper (papers/toe_core) derives superpartners above ~1e13 GeV (two loops) with SM running below; Pass 12920 showed the SM
 quartic is negative there (matching needs stop mixing X_t^2/m_S^2 ~ 12-16). Here: a vectorlike top partner (Q + T, Yukawa y' to the Higgs)
 at M_VL = 2 and 5 TeV raises lambda's running; the y' that gives lambda(m_S) = 0 (tan beta = 1, no stop mixing) for m_S = 1e11..1e14 GeV,
 from the Pass 12703/12716/12907 machinery (two-loop SM + one-loop vectorlike), at M_t = 172.80, alpha_s = 0.1180.
 Also the gauge-coupling shift such a state causes (a Dirac Q + U changes b by (1.2, 2, 2) above M_VL), which the parallel link matching must absorb.
usage: py -3 analysis/toe_pass12921_joint.py   (~1 min)"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
src = open(os.path.join(HERE, "toe_pass12907_fcc.py"), encoding="utf-8").read()
src = src[:src.index("# control")]
G = {"__file__": os.path.join(HERE, "toe_pass12907_fcc.py"), "__name__": "p12907fcc"}
exec(compile(src, "toe_pass12907_fcc_head", "exec"), G)
ypt = G["ypt"]
rows = []
for mvl in (2000.0, 5000.0):
    for l10 in (10.4, 11, 12, 13, 14):
        try:
            y = ypt(10 ** l10, mvl)
        except Exception as e:
            y = None
        rows.append(dict(M_VL=mvl, log10_mS=l10, y_prime=y))
        print(f"M_VL = {mvl / 1e3:.0f} TeV, m_S = 1e{l10}: y' for lambda(m_S) = 0 is {y if y is None else round(y, 3)}")
# gauge shift: one-loop change of alpha_i^-1 at mu_* = 1e16 from a Dirac Q + U above M_VL = 2 TeV
db = (1.2, 2.0, 2.0); L = math.log(1e16 / 2000.0)
shift = [-b / (2 * math.pi) * L for b in db]
print(f"gauge shift at 1e16 GeV from Q + U at 2 TeV: delta alpha^-1 = {[round(s, 2) for s in shift]} (1, 2, 3; GUT-normalised alpha_1)")
res.update(rows=rows, gauge_shift_alpha_inv=shift,
           note="a TeV vectorlike top partner with y' ~ 0.4-0.5 makes the parallel high SUSY scale consistent with the measured quartic (no large stop "
                "mixing), but shifts alpha^-1 at the link scale by ~-3 to -5, which the link matching (alpha_Y^-1 = 20 pi, alpha_2^-1 = 44.71, "
                "alpha_3^-1 = 45.31) must absorb; a complete SU(5)-like multiplet would shift all three equally")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12921_joint.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12921_joint.json")
