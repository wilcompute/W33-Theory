"""Pass 13055: axion overproduction, b_F, contact coefficient."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13055():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13055.json")))
    assert d["axiogenesis"]["8e+08"]["relic_over_DM"] > 7 and 50 < d["qcd_axion"]["ma_min_meV"] < 56
    assert abs(d["bF"]["b_light_only"] - 7) > d["bF"]["tolerance"] and d["bF"]["b_with_partners"] < 0
    assert 0.05 < d["contact_c_M11_1.2e+16"] < 0.1
