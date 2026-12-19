"""Pass 12988: flux bound, two-angle prediction, decoupling rate, scalars."""
import json, os
r = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "toe_pass12988_points.json"), encoding="utf-8"))

def test_flux_bound(): assert r["max_R_flux"] == 1
def test_vub_prediction_misses(): assert min(r["predicted_Vub"]) > 1.4 * .0039 and len(r["two_angle_solutions"]) >= 8
def test_decoupling_tends_to_two(): s = r["decoupling"]["slopes"]; assert all(b < a for a, b in zip(s, s[1:])) and -2.05 < s[-1] < -1.7
def test_flux_along_b_minus_l_splits_families(): f = r["flux_along_B_minus_L"]; assert len(set(f["0"].values())) == 1 and len(set(f["1"].values())) > 1
