"""Pass 12971: ACT DR6 CMB lensing amplitude (Qu et al., arXiv:2304.05202): A_lens = 1.013 +- 0.023 (vs Planck 2018 LCDM) and
1.005 +- 0.023 (vs ACT DR4 + WMAP).  B''s ULA second-DM branch predicts lensing 1.5-3.5% low (Pass 12912: A_lens 0.965-0.985); A and the
generic-axion branch predict 1.0.  Likelihood ratio L(ULA)/L(1.0) over both baselines and the predicted range -> multiplies the ULA end of
B''s second-DM row (change policy rule (a): published measurement, previously only forecast)."""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lr = {}
for base, m in (("Planck18", 1.013), ("ACTDR4+WMAP", 1.005)):
    for x in (0.965, 0.985):
        lr[f"{base}|x={x}"] = math.exp(-((m - x) ** 2 - (m - 1.0) ** 2) / (2 * 0.023 ** 2))
res = dict(likelihood_ratios=lr, factor_range=[min(lr.values()), max(lr.values())], source="arXiv:2304.05202")
print(res)
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12971_act_lensing.json"), "w"), indent=1)
