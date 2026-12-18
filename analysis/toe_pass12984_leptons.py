"""Pass 12984, part 3: lepton charge patterns on one footing (mass-splitting window, both orderings), eps taken from the quark fit that each pattern belongs to."""
import json, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "data"); res = {}
src = open(os.path.join(ROOT, "analysis", "toe_pass12984_family_o3.py"), encoding="utf-8").read(); body = src[src.index("n = 600000; C ="):src.index("for l, tag in (((1, -1, 0)")].replace('res["leptons"] = {}', "")
e1, e2 = (10 ** np.load(os.path.join(D, f))["H"][:, 0].astype(float) for f in ("toe_pass12984_models.npz", "toe_pass12983_models.npz"))
def run(l, s, eps, reps=6):
    G = dict(np=np, rg=np.random.default_rng(11), eps=eps); exec(body, G); q = [G["lep"](l, s) for _ in range(reps)]; h = sum(x["hits"] for x in q); w = [x for x in q if x["hits"]]; med = lambda k: [float(np.average([x[k][i] for x in w], weights=[x["hits"] for x in w])) for i in range(3)] if w else None
    return dict(P=h / (600000 * reps), hits=h, normal=float(np.average([x["normal"] for x in w], weights=[x["hits"] for x in w])) if w else None, sum_mnu_eV=med("sum_mnu_eV"), mee_eV=med("mee_eV"))
for tag, ls, eps in (("SO(10) allowed: (1,0,-1) in some order", ((1, -1, 0), (-1, 1, 0), (1, 0, -1), (-1, 0, 1), (0, 1, -1), (0, -1, 1)), e1), ("no family charge", ((0, 0, 0),), e1), ("same as quarks (3,2,0) in some order, Pass 12983", ((3, 2, 0), (0, 2, 3), (2, 3, 0)), e2), ("free lepton charges (1,0,0) type, Pass 12983", ((1, 1, 0), (0, 0, 1), (1, 0, 0)), e2)):
    best = max(((run(l, s, eps, 1), l, s) for l in ls for s in range(min(0, 2 * min(l)), 2 * max(l) + 1)), key=lambda t: t[0]["P"]); r = run(best[1], best[2], eps); res[tag] = dict(charges=list(best[1]), majorana_spurion=best[2], **r); print(tag, res[tag])
a = res["SO(10) allowed: (1,0,-1) in some order"]["P"]; res["allowed_over_none"] = a / res["no family charge"]["P"]; res["allowed_over_quark_like_320"] = a / max(res["same as quarks (3,2,0) in some order, Pass 12983"]["P"], 1e-7); res["best_free_over_allowed"] = res["free lepton charges (1,0,0) type, Pass 12983"]["P"] / a; print({k: v for k, v in res.items() if "_over_" in k})
json.dump(res, open(os.path.join(D, "toe_pass12984_leptons.json"), "w"), indent=1, default=float)
