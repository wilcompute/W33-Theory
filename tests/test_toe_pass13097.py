import json, math, os, sys
R = os.path.join(os.path.dirname(__file__), ".."); sys.path[:0] = [os.path.join(R, "analysis"), os.path.join(R, "papers", "toe")]
import toe_pass13097 as P
def test_powers_and_loops():
    assert "A - B" in P.powers()[0].replace("-A + B", "A - B") and P.powers()[1] == "A*m**2*v*w/k**3"
    assert abs(P.flat(1, 1) - 7.09) < .01 and abs(P.flat(.5, .5) - 4 * P.flat(1, 1)) < .01
def test_instability(): assert P.morse(1.25, 3)[:3] == [0, 1, 2]
def test_link():
    s = {o["n"]: o["chi2"] for o in json.load(open(os.path.join(R, "research", "flavour_check", "power_link.json")))["scan"]}; assert s[1] < 1 and s[1.25] > 9 and s[2] > 100
    g = json.load(open(os.path.join(R, "data", "toe_pass13097.json")))["geometry"]; assert (g["stab_TY"], g["stab_det"], g["real_numbers_Q"]) == (1, 17, 7)
def test_ledger():
    import build; assert build.check() == []
