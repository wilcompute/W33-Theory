"""Pass 12946 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12946_flavour.json")))


def test_leptons_parallel_best():
    l = D["leptons"]
    assert l["parallel L = (0,0,1)"]["P"] > l["anarchy L = (0,0,0)"]["P"] > 0 and l["parallel L = (0,0,1)"]["P"] > l["hierarchical L = (2,1,0)"]["P"]


def test_su5_so10():
    s = D["su5"]
    assert s["T1 = T2 (10 symmetric)"]["P"] < 0.002 < s["F1 = F2 (5bar symmetric)"]["P"] and D["so10_T_equals_F"]["P"] < 0.002


def test_cabibbo_and_robustness():
    c = D["cabibbo"]
    assert abs(c["pull"]) < 1 and c["expected_hits"] > 1 and 0.02 < c["narrow_grammar"]["P_hit_this_close"] < 0.2
    assert all(v["FN"] > 5 * v["best_12_symmetric"] for v in D["robustness"].values())
