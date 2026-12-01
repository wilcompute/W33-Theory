r"""Pass 12776 round: assemble the crossover estimate for the original SM vertex code from the exact single-vertex couplings.
'restricted' (like for like): g_m and J both from errors confined to their own logical's support (g_m scaled from one representative by the
perturbative class sum); 'full': g_m with excursions over all 15 sites, J restricted (an upper bound on g_m/J if J's own excursions are
weaker, a guide otherwise).  Crossing of g_m/J with the finite-size crossover band 2.36-2.61, vs the perturbative crossing.
usage: py -3 analysis/explore_pass12776_round.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
F = json.load(open(os.path.join(ROOT, "data", "explore_pass12776_vertex_exact.json")))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12776_vertex_restricted.json")))
out = {}
for name in ("original", "balanced"):
    rows = F[name]["rows"]; rr = R[name]["rows"]; gs = np.array([x["g"] for x in rows])
    cjs = sorted({k.split("CJ")[1] for k in rows[0] if k.startswith("J_exact")})
    out[name] = {}
    for cj in cjs:
        pert = np.array([x[f"ratio_pert_CJ{cj}"] for x in rows])
        Jf = np.array([x[f"J_exact_CJ{cj}"] / x[f"J_pert_CJ{cj}"] for x in rows])
        restricted = pert * np.array([x["restricted_over_pert"] for x in rr]) / Jf
        full = np.array([x[f"ratio_exact_CJ{cj}"] for x in rows])
        def cross(y, target):
            for k in range(len(gs) - 1):
                if (y[k] - target) * (y[k + 1] - target) <= 0 and y[k] > 0 and y[k + 1] > 0:
                    return float(gs[k] + (gs[k + 1] - gs[k]) * (np.log(target) - np.log(y[k])) / (np.log(y[k + 1]) - np.log(y[k])))
            return None
        out[name][f"CJ{cj}"] = dict(g=gs.tolist(), ratio_pert=pert.tolist(), ratio_restricted=restricted.tolist(), ratio_full=full.tolist(),
                                    J_exact_over_pert=Jf.tolist(),
                                    crossing={k: [cross(y, 2.36), cross(y, 2.61)] for k, y in (("pert", pert), ("restricted", restricted), ("full", full))},
                                    min_ratio={k: float(y.min()) for k, y in (("pert", pert), ("restricted", restricted), ("full", full))})
        c = out[name][f"CJ{cj}"]
        print(f"{name} C_J={cj}: crossing g/Delta (band 2.36-2.61) pert {c['crossing']['pert']}, restricted {c['crossing']['restricted']}, full {c['crossing']['full']}; "
              f"min ratio {np.round(list(c['min_ratio'].values()), 2).tolist()}", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12776_round.json"), "w"), indent=1)
