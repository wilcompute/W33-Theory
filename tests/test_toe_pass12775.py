"""Pass 12775."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12775_round.json")))
P = json.load(open(os.path.join(ROOT, "data", "explore_pass12775_potts.json")))
T = json.load(open(os.path.join(ROOT, "data", "explore_pass12775_transfer.json")))


def test_no_balanced_parity_code():
    for c in ("c=-w5", "c=1"):
        assert R["parity_codes"][c]["balanced"] == 0
        assert R["parity_codes"][c]["census"] == {"dA=1,dB=3": 8400, "dA=3,dB=7": 13440}


def test_strip_converges_steepness_flat():
    g = [P[k]["gstar_over_J"] for k in ("2x4", "2x5", "2x6")]
    s = [P[k]["steepness"] for k in ("2x4", "2x5", "2x6")]
    assert g[0] < g[1] < g[2] < 2.45 and (g[2] - g[1]) < (g[1] - g[0])
    assert max(s) / min(s) < 1.05


def test_transfer_fine_step_matches_perturbative():
    r = {x["dt"]: x for x in T["rows"]}
    assert r[1.6]["max_Pb"] < 0.01 and r[0.8]["max_Pb"] < 0.01
    assert abs(r[0.2]["delta"] / 1.5e-3 - 1) < 0.1 and r[0.2]["two_qutrit_gates"] < 6.7e5


def test_colour_twist_baryon_operator_top_class():
    for k in ("w1", "w2", "w3"):
        nl = R["twists"][k]["neutral_logicals"]
        assert nl["holomorphic: d^c d^c u^c N"]["KJ"] == "169/32"
        assert all(v["KJ"] == "27/8" for key, v in nl.items() if key.startswith("mixed"))


def test_other_track_balanced_code_deconfined():
    B = json.load(open(os.path.join(ROOT, "data", "explore_pass12775_balanced_check.json")))
    b = B["balanced"]
    assert b["dA"] == b["dB"] == 3 and b["C_m"] == "4" and B["r_weight"] == 14
    assert min(b["g_m_over_J_range"]) > 3 * 2.614
