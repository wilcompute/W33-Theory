import json, os
D = os.path.join(os.path.dirname(__file__), "..", "data")
one = lambda n: json.load(open(os.path.join(D, "toe_pass13174_" + n + ".json")))

def test_fixed_weight_no_split():
    r = one("wilson"); assert len(r) == 12 and all(x["left"] == ["3", "3", "3"] and x["all_minima"] == ["3/3/3"] for x in r)

def test_height_in_matter():
    r = one("rank"); assert r["one"] == {"SU(3) x SU(2) x SU(2) + 1 charges": 27} and r["two_same_kind"] == {"SU(3) x SU(2) + 1 charges": 18, "SU(3) + 2 charges": 18}
    assert r["meet_full"] == {"SU(3) x SU(2) + 0 charges": 36, "SU(3) x SU(2) x SU(2) + 1 charges": 9} and r["mass_meetings_between_copies_common_rule"] == 27

def test_extras_and_pairs():
    m = one("meet"); assert m["heavy_from_height"] == 10 and m["left_light"] == 17 and m["dirac_other"] == 0 and m["dirac_same_copy"] == 81
    assert all(v for v in m["neutral_pairs"].values()) and len(m["neutral_pairs"]) == 9 and all(k.startswith("(True") for k in m["next_order"])

def test_neutrinos():
    q = one("neutrino"); c = q["cases"]; assert .3 < c[0]["both_large"] < .42 and max(c[1]["both_large"], c[2]["both_large"]) < 1e-4 and .03 < c[0]["below_s13"] < .06 and abs(q["threefold_s12"] - .341) < .001

def test_heights_equal_and_moving():
    assert all(s["equal"] < s["two"] < s["one"] for s in one("height")["sea"].values())
    f = one("frame"); assert [len(set(round(x, 3) for x in r["strength_by_direction"])) for r in f["frames"]] == [2, 2, 2, 1, 1] or [r["places"] for r in f["frames"] if max(r["strength_by_direction"]) - min(r["strength_by_direction"]) < 1e-6] == [6, 7]
    assert all(s["common"] == 1 for s in f["stay"].values()) and [f["stay"][k]["first_copy"] for k in "456"] == [1, 0, 0]
    a = f["spectrum"]; assert max(abs(x - y) for k in "56" for x, y in zip(a["4"], a[k])) < 1e-8
