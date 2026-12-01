"""Pass 12760."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12760_round.json")))


def test_no_jump_code_beats_gddr7_energy():
    nj = R["no_jump_code"]
    c12 = [c for c in nj["codes"] if c["n"] == 12][0]
    assert c12["efficiency"] > 0.9 and c12["energy_per_bit"] < 0.6 * nj["gddr7_like"]["energy_per_bit"]
    assert [c for c in nj["codes"] if c["n"] == 4][0]["N"] == 17


def test_noisy_syndrome_qutrit_advantage():
    g = R["golay_noisy_syndrome"]
    assert g["qutrit"]["pseudo_threshold"] > 2 * g["qubit"]["pseudo_threshold"]


def test_c_validation():
    v = R["c_validation"]
    assert abs(v["pull_combined"]) < 2 and v["combined"] < v["bound"]


def test_transversal():
    t = R["transversal"]
    assert t["SL23_size"] == 24 and t["golay_11"]["transversal_count"] == 24 and t["code_513"]["transversal_count"] < 24
