import glob, json, os, sys
A = os.path.join(os.path.dirname(__file__), "..", "analysis"); D = os.path.join(A, "..", "data"); sys.path.insert(0, A)
J = lambda n: [r for p in glob.glob(os.path.join(D, "toe_pass13170_" + n + ".json")) for r in json.load(open(p))]
one = lambda n: json.load(open(os.path.join(D, "toe_pass13170_" + n + ".json")))

def test_five_is_the_last():
    g = {(r["rule"], r["places"]): r["group"] for r in one("five")["rows"]}
    assert [g["far", n] for n in range(2, 8)] == ["SU(2)", "SU(2)^3", "SU(3)^3", "E6", "endless", "endless"] and g["near", 7] == "SU(7)"
    s = one("signs"); assert s["good_signs_five"] == 512 and s["patterns_tried"] == 2 ** s["free_signs"] == 32 and s["best_lowest"] < -.99

def test_two_witnesses_freeze_or_lose():
    r = J("pieces_*"); two = [x for x in r if x["witnesses"] == 2]; assert two and all(x["exactly_closed"] > .98 or x["around"] < .1 for x in two)
    assert any(x["around"] > .5 and x["exactly_closed"] < .4 for x in r if x["witnesses"] == 4)

def test_grown_from_one():
    r = [x for x in J("grow_*") if not x["noted"]]; assert len(r) == 16
    assert sum(x["tree"] == "4+1" for x in r) == 12 and sum(x["tetrahedron"] for x in r) == 8 and not any(x["first_tree"] == "4+1" and x["tree"] == "3+2" for x in r)
    assert all(x["small_law"] == "A2+A1" for x in r if x["tetrahedron"]) and sum(x["small_law"] == "A2+A1" for x in r) == 12

def test_blur_does_not_help():
    assert max(x["SU3"] for x in J("blur")) < .5

def test_strengths():
    s = one("strength"); assert abs(s["colour_predicted"] - .074) < .001 and 7.5 < s["extras"]["doublet halves"]["log10_mass"] < 8.5
    assert [r["n"] for r in s["rows"] if r["log10_MU"] and r["log10_MU"] < 19.09] == [5, 6]
