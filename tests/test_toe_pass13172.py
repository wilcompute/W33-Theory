import json, os
D = os.path.join(os.path.dirname(__file__), "..", "data")
one = lambda n: json.load(open(os.path.join(D, "toe_pass13172_" + n + ".json")))

def test_composite_fits_only_five():
    q = one("sixteenth"); assert [r["places"] for r in q["rows"] if r["matches"]] == [5]
    assert [n for n in range(1, 60) if n * n - 7 * n + 10 == 0] == [2, 5] and all((int(r["linear"]) == int(r["composite"])) == (r["places"] == 5) for r in q["rows"])

def test_only_difference_is_conserved():
    c = one("sixteenth")["charges"]; assert c["B_minus_L"] == ["-1"] and len(c["B"]) == len(c["L"]) == 2 and .5e16 < one("sixteenth")["scale"] < 2e16

def test_three_copies():
    r = one("three"); assert r["four"] == 9 and r["each"] == [36] * 3 and r["pairwise"] == [9] * 3 and r["union"] == 90 and r["orbit_sizes"] == [3] * 3 + [12] * 3 + [27] * 3 and all(r["each_spare_owns_a_27"])
    assert r["copies_moved_by"] == [[[4, 5, 6], 9]] and r["spare_exchange_in_copy_of"] == {"(4, 5)": 6, "(4, 6)": 5, "(5, 6)": 4} and one("copies")["orbits"] == [36, 90]

def test_split_is_four_and_one():
    r = one("split"); assert len(r) == 12 and all(x["groups"] == [4, 1] and x["e41"] < x["e32"] for x in r)

def test_partners_and_square():
    p = one("partners"); assert [x["meeting"] for x in p["repair"]] and all(abs(x["meeting"] - x["n"] ** 2) < 1e-9 and abs(x["far"] - x["n"]) < 1e-9 and abs(x["far_lowest"] - x["n"]) < 1e-9 for x in p["repair"])
    e = {x["L"]: x["per_place"] for x in p["ring"]}; e.update({n: one(f"ring_{n}")["per_place"] for n in (13, 14, 15, 16)}); assert e[5] > e[8] > e[11] > e[14] > 0 and e[6] > e[9] > e[12] > e[15] > 0 and e[7] > e[10] > e[13] > e[16] > 0
