"""Pass 12933 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12933_round.json")))


def test_axion_scale_and_proton():
    a = D["axion"]["n=4 flat direction / Kim-Nilles, f = sqrt(M_SS Mbar)"]
    assert 1e14 < a["f_a"] < 5e14 and a["m_a_ueV"] < 0.1
    assert D["proton_MX_3e+14"]["factor_short"] > 1e4


def test_threshold_upper_bound():
    t = D["threshold"]
    assert t["beta_lambda"] < 0 and t["M_SS_min_over_mu0"] < 0.1 and 2e10 < t["mu0"] < 5e10


def test_consistent_bf():
    b = D["prescription_BF_consistent"]
    vals = sorted(v["BF_I_II"] for v in b.values())
    assert 1.5 < vals[0] < 5 and vals[1] > 20
