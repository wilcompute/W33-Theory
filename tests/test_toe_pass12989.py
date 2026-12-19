"""Pass 12989: three shared points anywhere on the sphere cannot give |V_ub|; solver control; area rule."""
import json, os
r = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "toe_pass12989_triangle.json"), encoding="utf-8"))

def test_control(): assert r["control_recovered"][0] == r["control_recovered"][1] >= 8
def test_no_solution(): assert not r["solutions"] and r["min_Vub_with_Vus_Vcb_right"] > 1.4 * .0039
def test_area_rule(): assert abs(r["area_rule"]["phase"] - r["area_rule"]["area"]) < 1e-9
