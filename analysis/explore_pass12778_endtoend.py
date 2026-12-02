r"""Pass 12778 (2): the local 8+6 code end to end -- from microscopic g/Delta to topological degeneracy on a torus.
Chain: (i) exact separate couplings g_m(g), J(g) of the 8+6 code (Pass 12777 two-block coset calculation, all excursions);
(ii) the other track's fifth-order simultaneous matter-hopping term for the same code (toe_20261201d_all_channel_mixed: J -> J (1 - c g^2),
c = 11.59695482; matter suppresses hopping), applied as truncated (1 - c g^2, trusted for c g^2 < 0.5) and resummed exp(-c g^2) bounds;
(iii) the resulting x = g_m/J fed into the vertex-lattice Z3 clock model (Pass 12774/12775) on 3x3 and 3x4 tori: twist-sector splitting
Delta_tw / J and r = Delta_tw / classical twist cost.  r -> 0 means the 3^2-fold topological degeneracy is restored (deconfined).
The full microscopic simulation (4 vertices x 16 qutrits = 3^64) is out of reach; this is the controlled effective chain.
usage: py -3 analysis/explore_pass12778_endtoend.py"""
import json, os, io, contextlib, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12775_potts.py"), encoding="utf-8").read().split("out = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12775_potts.py"), "__name__": "p"}
exec(src, G)
diags, e0, SECT = G["diags"], G["e0"], G["SECT"]
T = json.load(open(os.path.join(ROOT, "data", "explore_pass12777_twoblock.json")))["local_8p6"]["rows"]
MIX = json.load(open(os.path.join(ROOT, "data", "toe_20261201d_all_channel_mixed.json")))
c = 11.59695482
rows = []
for x in T:
    g = x["g"]; base = x["g_m"] / x["J_full"]
    rows.append(dict(g=g, ratio_separate=base, ratio_mixed_truncated=(base / (1 - c * g * g)) if c * g * g < 0.5 else None,
                     ratio_mixed_resummed=base * math.exp(c * g * g)))
out = dict(mixed_coefficient_local=c, rows=rows, lattices={})
for (Lx, Ly) in ((3, 3), (3, 4)):
    V, D = diags(Lx, Ly)
    cl = min(float(2 * D[(0, 0)].max() - 2 * D[q].max()) for q in SECT[1:])
    res = []
    for row in rows:
        for key in ("ratio_separate", "ratio_mixed_resummed"):
            xg = row[key]
            if xg is None:
                continue
            E00 = e0(V, D[(0, 0)], 1.0, xg); Et = min(e0(V, D[q], 1.0, xg) for q in SECT[1:])
            res.append(dict(g=row["g"], couplings=key, x=xg, twist_gap_over_J=Et - E00, r=(Et - E00) / cl))
            print(f"{Lx}x{Ly} g/Delta={row['g']:.2f} {key}: g_m/J={xg:.3f}  twist gap {Et-E00:.4f} J  r={(Et-E00)/cl:.4f}", flush=True)
    out["lattices"][f"{Lx}x{Ly}"] = dict(classical_twist_cost=cl, rows=res)
    del D


def cross(key, tgt=2.65):
    ys = [(r_["g"], r_[key]) for r_ in rows if r_[key]]
    for (g1, y1), (g2, y2) in zip(ys, ys[1:]):
        if (y1 - tgt) * (y2 - tgt) <= 0:
            return g1 + (g2 - g1) * (math.log(tgt) - math.log(y1)) / (math.log(y2) - math.log(y1))
    return None


out["g_window_upper_edge"] = {k: cross(k) for k in ("ratio_separate", "ratio_mixed_truncated", "ratio_mixed_resummed")}
print("deconfined window upper edge g/Delta (g_m/J = 2.65):", out["g_window_upper_edge"], flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12778_endtoend.json"), "w"), indent=1)
