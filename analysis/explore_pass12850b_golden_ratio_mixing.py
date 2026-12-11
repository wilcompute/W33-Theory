r"""Pass 12850b -- the A5 triplet found in H_1 of the 11-cell manifold is the golden-ratio flavour group.  Confront its
predictions with data.  Inputs (quoted, not fitted here): JUNO first data sin^2 th12 = 0.3092 +- 0.0087 (arXiv:2511.14593);
NuFIT 6.0 (NO) sin^2 th12 = 0.307 (+0.012/-0.011), sin^2 th13 = 0.02195 (+-0.00058), sin^2 th23 = 0.561 (+-0.015)
(arXiv:2410.05380; theta13/theta23 central values approximate).
Pure patterns: GR1 tan th12 = 1/phi; GR2 cos th12 = phi/2; TBM sin^2 = 1/3 (reference).  With charged-lepton (1-2) corrections the
neutrino-sector angle th12^nu obeys the sum rule
  cos delta = [t23 s12^2 + s13^2 c12^2 / t23 - s12nu^2 (t23 + s13^2 / t23)] / [sin(2 th12) s13],
so each pattern predicts the Dirac phase from measured angles; |cos delta| > 1 excludes it.
"""
import json, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
phi = (1 + 5 ** 0.5) / 2
pat = {'GR1 (A5, tan=1/phi)': 1 / (1 + phi ** 2), 'GR2 (cos=phi/2)': 1 - phi ** 2 / 4, 'TBM (reference)': 1 / 3}
juno = (0.3092, 0.0087); nufit = (0.307, 0.0115)
w1, w2 = 1 / juno[1] ** 2, 1 / nufit[1] ** 2
comb = ((juno[0] * w1 + nufit[0] * w2) / (w1 + w2), (w1 + w2) ** -0.5)
s13, s23 = 0.02195, 0.561
res = dict(inputs=dict(JUNO=juno, NuFIT6=nufit, naive_combination=[round(comb[0], 5), round(comb[1], 5)], s13sq=s13, s23sq=s23))
def cosdelta(s12sq, s12nu):
    t23 = math.sqrt(s23 / (1 - s23)); c12sq = 1 - s12sq; th12 = math.asin(math.sqrt(s12sq))
    return (t23 * s12sq + s13 * c12sq / t23 - s12nu * (t23 + s13 / t23)) / (math.sin(2 * th12) * math.sqrt(s13))
out = {}
for name, s in pat.items():
    o = dict(sin2_th12=round(s, 5), th12_deg=round(math.degrees(math.asin(math.sqrt(s))), 3),
             pull_JUNO=round((juno[0] - s) / juno[1], 2), pull_NuFIT=round((nufit[0] - s) / nufit[1], 2),
             pull_combined=round((comb[0] - s) / comb[1], 2))
    cd = [cosdelta(x, s) for x in (comb[0] - comb[1], comb[0], comb[0] + comb[1])]
    o['cos_delta_from_sum_rule(-1s,central,+1s)'] = [round(x, 3) for x in cd]
    o['delta_deg_central'] = round(math.degrees(math.acos(cd[1])), 1) if abs(cd[1]) <= 1 else None
    out[name] = o
res['patterns'] = out
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12850b_golden_ratio_mixing.json'), 'w'), indent=1)
