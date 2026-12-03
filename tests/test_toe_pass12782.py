"""Pass 12782."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_u1x_needs_nuc():
    A = L("explore_pass12782_breakthroughs.json")["U1_X_anomalies"]
    assert all(v == "0" for v in A["with_nuc"].values())
    assert A["without_nuc"]["X3"] == "1/8" and A["without_nuc"]["Xgrav"] == "1/2"
    assert A["two_X_values_on_code_sites"] == [-1, 1]


def test_colour_filtering_needs_three_divides_n():
    B = L("explore_pass12782_breakthroughs.json")["colour_filtering"]
    assert [int(N) for N, v in B.items() if v["filtering_possible"]] == [3, 6, 9]
