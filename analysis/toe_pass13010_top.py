"""Pass 13010, part 2.  Top mass against the coupling x of its heavy partner, r = x/y_t(v'), alpha_s = 0.1181, and x run from v' up to 1e15 GeV (lepton-type couplings have no QCD term)."""
import io, contextlib, json, math, os
import numpy as np
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "toe_pass12976_threshold.py"), encoding="utf-8").read().split("\nbase = predict(")[0]; G = {"__name__": "x", "__file__": os.path.join(os.path.dirname(os.path.abspath(__file__)), "toe_pass12976_threshold.py")}
with contextlib.redirect_stdout(io.StringIO()): exec(src, G)
P, f54, f45 = G["predict"], G["f54"], G["f45"]; out = {}
for lab, f in (("54", f54), ("45+", lambda r: f45(r, 1)), ("45-", lambda r: f45(r, -1))):
    for r in (1.01, 1.1, 1.25, 1.5, 1.75, 2., 2.5, 3.):
        try: d = P(f(r), a3=.1181); out[f"{lab},{r}"] = d["Mt"]; print(lab, "r", r, "x(v') = %.2f" % (r * .535), "M_t %.2f" % d["Mt"], "pull %.1f" % ((d["Mt"] - 172.6) / math.hypot(.33, .27)), flush=True)
        except Exception as e: print(lab, r, "no solution", type(e).__name__)
json.dump(out, open(os.path.join(G["ROOT"], "data", "toe_pass13010_top.json"), "w"), indent=1)
