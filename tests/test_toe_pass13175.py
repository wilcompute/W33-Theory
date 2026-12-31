import glob, json, os
D = os.path.join(os.path.dirname(__file__), "..", "data")
one = lambda n: json.load(open(os.path.join(D, "toe_pass13175_" + n + ".json")))

def test_equal_table():
    e = one("masses")["exact"]; assert abs(e[0] - .02) < 1e-9 and abs(e[1] - .02) < 1e-9 and abs(e[2] - 1.02) < 1e-9
    q = one("masses")["equal"]; assert q["ut"]["p"] < .001 and q["cb"]["p"] < .001 and q["us"]["p"] > .05 and q["ub"]["p"] > .05 and q["lepton_kept"]["below"] < .05
    s = one("steps"); assert s["db"]["p"] < .001 and s["cb"]["p"] < .01 and s["ut"]["p"] > .05

def test_all_generators():
    c = one("stabil"); assert c["count"]["same_field"] == {"same row": 15, "other row and column": 10} and c["count"]["two_families"] == {"same arrow": 15, "same row": 12, "other row and column": 10}
    r = c["three"]; assert len(r) == 7 and sum(x["ways"] for x in r) == 81
    for s in ("0.3", "1.0", "3.0"): o = sorted(r, key=lambda x: x["energy"][s]); assert o[0]["left"] == 15 and o[1]["left"] == 12

def test_strengths():
    r = one("strength"); assert len(r) == 18 and all(x["log10_MR"] and 10 < x["log10_MR"] < 11.7 and 15.2 < x["log10_MU"] < 16.4 for x in r)

def test_family_phase_breaks_by_itself():
    r = [json.load(open(p)) for p in glob.glob(os.path.join(D, "toe_pass13175_moving_1.2_*.json"))]; assert all(x["closed"] > .9 for x in r)
    c = {x["K"]: x["family_order"] for x in r if x["L"] == 6 and x["start"] == "cold"}; assert max(c[k] for k in c if k <= .25) < .05 and min(c[k] for k in c if k >= .3) > .5
    b = {x["K"]: x["family_order"] for x in r if x["L"] == 8 and x["start"] == "cold"}; assert b[.32] > .7 and b[.4] > .9

def test_correction_of_the_parallel_track():
    n = [(x["total"], x["three_kinds"]) for x in one("meet6")]; assert (n.count((45, 0)), n.count((27, 27)), n.count((0, 0))) == (3, 6, 27)
