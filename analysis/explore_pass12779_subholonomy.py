r"""Pass 12779: which SM sub-holonomies cage the balanced code's hopping?  Restrict the Z3 link-phase pattern to the span of subsets of
the SM charges (centre = 3B mod 3, colour Cartans, electroweak, lepton) and report the best leading |C_J|.
usage: py -3 analysis/explore_pass12779_subholonomy.py"""
import itertools, json, numpy as np, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12779_holonomy.py"), encoding="utf-8").read().split("vals = sorted")[0]
NS = {"__file__": os.path.join(HERE, "explore_pass12779_holonomy.py"), "__name__": "h"}; exec(src, NS)
basis, aA, Sg, W3, labels = NS["basis"], NS["aA"], NS["Sg"], NS["W3"], NS["labels"]
L_ = {n: i for i, n in enumerate(labels)}; cols = [L_[n] for n in labels if n.startswith("colour")]
def best_in(idx):
    b = None
    for co in itertools.product(range(3), repeat=len(idx)):
        full = np.zeros(basis.shape[1], int); full[idx] = co
        k = (basis @ full) % 3; v = abs((aA * W3[(Sg @ k) % 3]).sum())
        if b is None or v < b[0]: b = (v, {labels[i]: c for i, c in zip(idx, co) if c})
    return b
res = {}
for lab, idx in (("centre only (3B)", [L_["3B"]]), ("colour Cartans only", cols), ("colour + centre", cols + [L_["3B"]]),
                 ("electroweak only (6Y, 2T3)", [L_["6Y"], L_["2T3"]]), ("lepton only", [L_["L"]]), ("B + L only", [L_["3B"], L_["L"]]),
                 ("colour + centre + L", cols + [L_["3B"], L_["L"]]), ("all", list(range(len(labels))))):
    v, h = best_in(idx); res[lab] = dict(C=v, suppression=float(aA.sum() / v), leading_R=4.0 / v, holonomy=h); print(f"{lab:28s}: best |C_J| {v:.4f} ({aA.sum()/v:.2f}x) -> leading R {4.0/v:.2f}  {h}")

json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12779_subholonomy.json"), "w"), indent=1)
