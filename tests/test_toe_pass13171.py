import glob, json, os
D = os.path.join(os.path.dirname(__file__), "..", "data")
one = lambda n: json.load(open(os.path.join(D, "toe_pass13171_" + n + ".json")))
F = lambda: {(r["rule"], r["N"], r["sharp"], r["L"]): r for p in glob.glob(os.path.join(D, "toe_pass13171_onefield_*.json")) for r in [json.load(open(p))]}

def test_square_gives_the_rule():
    q = one("square")
    for r in q["rows"]:
        f = r["carrier_is_fermion"]; assert r["far"] == ["disturb" if f else "commute"] and r["near"] == ["commute" if f else "disturb"]
        assert (r["energy_from_far_pairs"] < 1e-12) == f and r["spread_of_energy"] > 1
    assert [x["far_disturb"] for x in q["four"] if x["local"] and x["alive"]] == [1] and all(r["lowest_of_mirrors"] == -r["anomaly_places_plus_pairs"] == 5 - r["places"] for r in q["five"])

def test_family():
    q = one("family"); assert sorted(q["charges"]["places"] + q["charges"]["pairs"]) == sorted(["1/3"] * 3 + ["0", "-1", "1"] + ["-2/3"] * 3 + ["2/3"] * 3 + ["-1/3"] * 3) and q["charges"]["sum_Y3"] == "0"
    assert [r["zero_states"] for r in q["rows"]] == [r["from_shapes"] for r in q["rows"]] == [6, 36, 420] and sum(x["dim"] for x in q["five"]) == 9800
    assert sorted(x["dim"] for x in q["five"])[:5] == [1, 1, 5, 5, 40]

def test_seven_places_finite_not_a_force():
    r = {x["places"]: x for x in one("seven")["rows"]}; assert [r[n]["mirrors"] for n in range(3, 8)] == [3, 9, 36, 126, 126] and [r[n]["force_possible"] for n in range(3, 8)] == [True, True, True, False, False]

def test_spinor_has_no_colour():
    assert all(c < 10 for o, c, _ in one("spinor")["subgroups"] if o > 1) and one("spinor")["permutations_of_three"] == 6

def test_strengths():
    f = one("strength")["fit"]; assert 3.4 < f["partners_measured"][0] < 3.52 and 15.9 < f["partners_measured"][1] < 16.1

def test_steep():
    r = {(x["unit"], x["act"]): x["SU3_given_41"] for x in one("steep")["rows"]}; assert r[1, "pair"] > r[1, "single x1"] + .2 and r[3, "pair"] > r[3, "single x1"] + .2

def test_law_and_light():
    r = F(); assert all(r["quantum", N, 1.2, 8]["exactly_closed"] > .85 for N in (2, 3, 4, 5))
    for N in (6, 12):
        for L in (8, 10): assert r["quantum", N, 1.2, L]["ratio_long_to_short"] > .85 and r["quantum", N, 1.2, L]["difference"][0] > 10 * r["quantum", N, 1.2, L]["difference_err"][0]
    for L in (8, 10): assert r["quantum", 5, 1.2, L]["ratio_long_to_short"] < .3 and r["quantum", 12, .8, L]["difference"][0] < .06 and r["witness", 12, 20, L]["difference"][0] > .4
    assert r["witness", 3, 20, 8]["exactly_closed"] > .99 and r["witness", 2, 20, 8]["exactly_closed"] > .99
