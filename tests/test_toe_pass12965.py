"""Pass 12965 (Claude track): flag line-bundle sums, E6SSM unification."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def test_canonical_trivial_and_one_bundle_protected():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass12965_flag_bundles.json")))
    assert d["canonical"]["indices"] == [-1, -1, -1] and d["canonical"]["c2"] == ["0", "0"]
    o = d["one_bundle_three_families"]
    assert o["indices"] == [-3, 0, 0] and o["c2"] != ["0", "0"]
    s = d["search_|p|,|q|<=4"]["by_family_distribution_and_protection"]
    assert s["((3, 0, 0), True)"] == 18 and s["((1, 1, 1), False)"] == 1
    assert d["parallel_sum_rule_max_residual"] < 1e-12 and d["tree_yukawa_allowed"] is False
    assert len(d["dim5_yukawa_with_End_singlet"]) == 2

def test_index_formula_by_hand():
    ind = lambda p, q: p * q * (p + q) // 2
    assert ind(-1, -2) == -3 and ind(0, 2) == 0 and ind(1, 0) == 0
    assert [ind(2, -1), ind(-1, 2), ind(-1, -1)] == [-1, -1, -1]

def test_e6ssm_doublets_need_low_mgut():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass12965_e6ssm_unif.json")))
    assert d["nD=0,nT=0"]["mismatch"] < -5
    assert abs(d["nD=2,nT=0"]["mismatch"]) < 1.5 and d["nD=2,nT=0"]["M23"] < 1e15
