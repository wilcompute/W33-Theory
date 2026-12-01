r"""Pass 12772 (1b): at the SM-code ratio J = 12/49 (K = 1, h = 0.1), scan the matter on-site (charge-gap) coupling g of
explore_pass12772_matter.py from g = 0 (the Pass 12770 model: static charges, unique Higgs ground state with gap 12J) to g = 3 (charges
gapped: 9 quasi-degenerate electric sectors).  Lowest 12 levels by LOBPCG; spread of the lowest 9 vs gap to the 10th.
usage: py -3 analysis/explore_pass12772_gscan.py"""
import json, os, time, warnings
import numpy as np
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
G = {"__file__": os.path.join(HERE, "explore_pass12772_matter.py"), "__name__": "x"}
exec(open(os.path.join(HERE, "explore_pass12772_matter.py"), encoding="utf-8").read(), G)
J = 12 / 49; out = dict(J=J, h=0.1, rows=[]); X0 = None
for g in (3.0, 1.0, 0.3, 0.1, 0.0):
    t0 = time.time(); w, X0 = G["lowest"](J, 0.1, g, X0=X0)
    rel = (w - w[0]).tolist()
    out["rows"].append(dict(g=g, levels_minus_E0=rel, spread9=rel[8], gap_9_10=rel[9] - rel[8], E1_E0=rel[1],
                            ratio=rel[8] / (rel[9] - rel[8]) if rel[9] > rel[8] else None))
    print(f"g = {g:.2f}: levels - E0 {np.array2string(np.array(rel), precision=5, max_line_width=250)}  ({time.time()-t0:.0f}s)", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12772_gscan.json"), "w"), indent=1)
