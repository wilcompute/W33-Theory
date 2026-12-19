"""Pass 12992: B-L origin of the local coupling; leptons need their own points."""
import json, os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data"); J = lambda n: json.load(open(os.path.join(D, f"toe_pass12992_{n}.json"), encoding="utf-8"))

def test_b_minus_l_charges():
    Y = {"U": 2 / 3, "D": -1 / 3, "E": -1}; assert [round(2 * y * 3) for y in Y.values()] == [4, -2, -6]           # SU2 singlets: B-L = 2Y -> 4/3, -2/3, -2
def test_fits(): r = J("odd"); assert all(v["chi2"] < 1 for v in r.values()) and .02 < r["B-L odd, 1 : -1/2"]["s_u"] < .03
def test_leptons_fail_on_quark_points(): assert all(v["chi2"] > 100 for k, v in J("bl").items() if k.startswith("leptons"))
