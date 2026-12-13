"""Pass 12947 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12947_flavour.json")))


def test_joint_picks_parallel_5bar():
    j = D["joint_su5"]
    assert tuple(j["any"]["F"]) == (1, 1, 0) and j["anarchic 5bar F=(0,0,0)"]["P"] < j["any"]["P"]


def test_so10_and_0nubb():
    assert D["so10_two_higgs"]["P"] < 0.01
    assert 0.5e-3 < D["0nubb"]["mbb_median"] < 6e-3 and 0.058 < D["0nubb"]["sum_median"] < 0.065


def test_bprime_flavour():
    assert all(v["dT"] < 0.1 and v["Vtb"] > 0.99 for v in D["Bprime_flavour"].values())
