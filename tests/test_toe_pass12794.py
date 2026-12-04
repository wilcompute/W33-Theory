"""Pass 12794."""
import glob, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_thermometer_formula_and_dip():
    T = L("explore_pass12794_thermometer.json")
    for r in T["deformed_haar"]: assert abs(r["C_ann_direct"] - r["C_ann_formula"]) < 1e-3
    assert min(r["C_ann_direct"] for r in T["deformed_haar"]) < 0.7 and T["model"]["min_C"] > 0.3


def test_disclination_rules():
    D = L("explore_pass12794_disclination.json")["table"]
    for r in D["triangular (d0 = 6)"]: assert (r["effect"] == "none") == (r["degree"] % 3 == 0) and r["effect"] in ("none", "filter")
    for r in D["square (d0 = 4)"]: assert (r["effect"] == "cage") == (r["degree"] % 2 == 1)


def test_large_spin_converges_to_bare():
    rs = [json.load(open(p)) for p in glob.glob(os.path.join(ROOT, "data", "explore_pass12793_jastrow_S*_U0.5_*_L6_V0.0.json"))]
    best = {}
    for r in rs:
        if r["S"] not in best or r["E0_per_plaq"] < best[r["S"]]["E0_per_plaq"]: best[r["S"]] = r
    g = {S: r["g2"] for S, r in best.items()}
    assert g[16] < g[12] < g[8] and 0.25 < g[16] < 0.33


def test_coulomb_form():
    import numpy as np
    rs = [json.load(open(p)) for p in glob.glob(os.path.join(ROOT, "data", "explore_pass12794_coulomb_S1_U0.5_r*_L6_s*.json"))]
    E = {}
    for r in rs: E.setdefault(r["r"], []).append((r["E_total"], r["G0_minus_Gr"]))
    m = {k: (np.mean([a for a, _ in v]), v[0][1]) for k, v in E.items()}
    d = [m[k][0] - m[0][0] for k in (1, 2, 3)]
    assert d[0] < d[1] < d[2]                                                # attractive pair: energy rises with separation
    ue = [2 * d[i] / m[k][1] for i, k in enumerate((1, 2, 3))]
    assert all(8 < u < 16 for u in ue)
