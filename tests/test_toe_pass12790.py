"""Pass 12790."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_matter_parity_selects_one_dressing():
    M = L("explore_pass12790_matterparity.json")
    w3 = [r for r in M["rows"] if r["weight"] == 3]
    for hol in (True, False):
        for lab in ("N^+", "N^-"):
            pm = {r["P_M"]: r["count"] for r in w3 if r["holomorphic"] == hol and r["N_realisation"] == lab}
            assert pm.get(1) == pm.get(-1)                       # each operator: one realisation even, one odd
    assert all(r["P_M"] == 1 for r in M["rows"] if r["weight"] == 4)
    assert any("L Q d^c N^-1" in x for x in M["examples"]["w3 hol N^- P_M=1"])


def test_proton_vR_correlation():
    C = L("explore_pass12790_correlation.json")
    assert C["0.5"]["corr_log_vR_log_tau"] < -0.85 and C["1.0"]["corr_log_vR_log_tau"] < -0.8
    assert C["portal_sign_given_superK"]["0.5"]["P_vR_above_mu0_given_superK"]["mu0_central"] < 0.15


def test_forward_walking_linear_photon_L6():
    F = [r for r in L("explore_pass12790_fw.json") if r["L"] == 6][0]
    shp = [x / F["fw20"][-1] for x in F["fw20"]]
    assert abs(shp[1] - 0.866) < 0.05 and 0.45 < shp[0] < 0.7                 # linear-photon shape, not RK-flat or q^2
    assert abs(F["fw20"][0] / F["fw20"][-1] - F["fw10"][0] / F["fw10"][-1]) < 0.05
