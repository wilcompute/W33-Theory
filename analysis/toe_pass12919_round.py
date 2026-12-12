"""Pass 12919 (Claude track): a UV boundary at an intermediate scale as the origin of mu0.
 Framework: the Higgs quartic is set to zero at a scale M* by a boundary condition there (high-scale SUSY with tan(beta) -> 1 on a D-flat direction,
 lambda(M*) = (g^2 + g'^2)/8 cos^2(2 beta) -> 0; gauge-Higgs unification; a Higgs modulus at a string threshold), with the SM below M*. If M* is
 the scale where supersymmetry is broken, F ~ M*^2 and the gravitino weighs m_3/2 = F/(sqrt3 Mbar_Pl). Here: m_3/2 implied by mu0 across the
 2025 inputs (Passes 12913-12914), and the comparison with v/sqrt3 (the sqrt(v M_Pl) coincidence of Pass 12917 restated) and with the TeV scale.
usage: py -3 analysis/toe_pass12919_round.py   (<1 s)"""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
MPl = 2.435e18; v = 246.22
grid = json.load(open(os.path.join(ROOT, "data", "toe_pass12913_round.json")))["mu0"]["grid"]
rows = []
for k, mu in grid.items():
    m32 = mu ** 2 / (math.sqrt(3) * MPl)
    rows.append(dict(inputs=k, mu0=mu, m32_GeV=m32, ratio_to_v_over_sqrt3=m32 / (v / math.sqrt(3))))
    print(f"M_t|alpha_s = {k}: mu0 = {mu:.2e} GeV -> F = mu0^2, m_3/2 = {m32:.0f} GeV ({m32 / (v / math.sqrt(3)):.2f} x v/sqrt3)")
lo, hi = min(r["m32_GeV"] for r in rows), max(r["m32_GeV"] for r in rows)
print(f"range over the 2025 inputs: m_3/2 = {lo:.0f}-{hi:.0f} GeV; v/sqrt3 = {v / math.sqrt(3):.0f} GeV")
res.update(rows=rows, m32_range=[lo, hi], v_over_sqrt3=v / math.sqrt(3),
           verdict=("the boundary relocates the question rather than answering it: mu0 = M* = sqrt(sqrt3 m_3/2 Mbar_Pl) with m_3/2 = 0.15-1.7 TeV over "
                    "the 2025 inputs. It becomes a prediction only if m_3/2 is fixed independently; m_3/2 ~ v/sqrt3 is the sqrt(v M_Pl) coincidence "
                    "(convention-ambiguous, Pass 12917). The gravitino (stable or long-lived, F ~ mu0^2) is the framework's one extra handle."))
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12919_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12919_round.json")
