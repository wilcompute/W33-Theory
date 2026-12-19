import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass13001_{n}.json")))
def test_flux_rule_fits():
    for i, c in ((3, 11.1), (12, 12.5)): d = load(f"threshold_{i}_0.6"); assert abs(d["split_c2_flux"]["chi2"] - c) < .1 and d["split_c2_ninety"]["chi2"] > d["split_c2_flux"]["chi2"] + 2
def test_independent_integrator():
    d = load("check"); E7 = [.0055, .00055, .03, .0004]
    for i in (12, 3): a, _, c = d[f"{i}_independent"]; assert all(abs(x - y) < .1 * e for x, y, e in zip(a, c, E7))
def test_only_majorana_seesaw(): assert min(v[0][0] for v in load("neutrino_C").values()) > 100 < min(v[0][0] for v in load("neutrino_E").values()) and min(v[0][0] for v in load("neutrino_A").values()) < 12
def test_sizes_rule_fails(): assert min(v["p"] for v in load("zeros").values()) > .1
