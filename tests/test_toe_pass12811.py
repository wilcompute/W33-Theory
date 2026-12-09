import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n): return json.load(open(os.path.join(ROOT, "data", n)))

def test_hypercharge_level_four_thirds():
    d = load("explore_pass12811_kacmoody.json")
    r = d["equal_levels"][0]
    assert abs(r["inv_aY"] / r["inv_a2"] - 4 / 3) < 0.01
    assert 16.3 < r["log10_M"] < 16.6

def test_orbifold_dictionary():
    d = load("explore_pass12811_orbifold.json")
    assert (d["perp"], d["affine"], d["lines_not_through_p"], d["directions_used"]) == (13, 27, 36, 12)
    assert d["lines_per_direction"] == [3] and d["agree_all_2925"] and d["AGL13_is_S3"]
