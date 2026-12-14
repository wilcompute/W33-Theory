"""Pass 12960 (Claude track): consistent M_t rows, ordering limit, flip map, parallel anomaly check."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n):
    return json.load(open(os.path.join(ROOT, "data", n)))

def test_slopes_and_ordering_limit():
    d = load("toe_pass12960_consistent_mt.json")
    assert d["A_slope_172p60"] > abs(d["A_slope_172p80_old"]) and abs(d["Bp_dy_dMt_172p60"]) < abs(d["Bp_dy_dMt_172p80_old"])
    assert abs(d["max_further_A_shift_from_ordering"]) < 1e-3

def test_flip_map():
    d = load("toe_pass12960_flip_map.json")
    assert 1.3 < d["odds_now"] < 1.5  # flip map computed at 1.41 (Pass 12960)
    assert d["flip_map"]["haloscope null over A's band (P(signal|A) ~ 0.3)"]["odds_after"] < 1.05
    assert d["coverage_40_400_new"] > d["coverage_40_400_old"] and d["coverage_ALPHA_phaseI_40_80_new"] > 0.2

def test_parallel_e6_anomaly_relation_dimension_and_index():
    mult = (-13, 18, -25, -28, 27); dims = (27, 78, 351, 351, 650); idx = (3, 12, 75, 84, 150)
    assert sum(m * d for m, d in zip(mult, dims)) == 0 and sum(m * i for m, i in zip(mult, idx)) == 0
