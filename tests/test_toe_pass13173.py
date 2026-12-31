import glob, json, os
D = os.path.join(os.path.dirname(__file__), "..", "data")
one = lambda n: json.load(open(os.path.join(D, "toe_pass13173_" + n + ".json")))

def test_three_families():
    q = one("matter"); assert q["weights"] == q["lines_each"] == [27] * 3 and q["lines_all"] == 81 and q["look_alike"]
    assert [t[1] for t in q["turns"]] == [[4, 5, 6], [5, 6, 4], [6, 4, 5]]

def test_no_mixing():
    q = one("matter")["meetings_ordered"]; assert q["445"] == q["446"] == q["455"] == 0 and q["444"] == 270
    m = one("mix")["meetings"]; assert m["444"]["three kinds"] == 162 and "three kinds" not in m["456"]
    assert all(set(k.split("-")[1] for k in x["moves"]) == {"none"} for x in one("mix")["moves"]) and all(set(x.values()) == {9} for x in one("matter")["twelve_moves"])

def test_second_split():
    r = {x["carriers"]: x["kinds"] for x in one("thresh")}; assert all(k == (["2+1", "2+1", "3"] if g <= .5 else ["2+1", "3", "3"]) for g, k in r.items())
    assert all(x["kinds"] == (["2+1", "3", "3"] if x["carriers"] else ["2+1", "2+1", "3"]) for x in one("second"))

def test_square_founds_a_law():
    r = [json.load(open(p)) for p in glob.glob(os.path.join(D, "toe_pass13173_repair_square_[23]_6_*_hot_*.json"))]; mid = [x for x in r if (x["N"], x["T"]) in ((2, 2), (2, 3), (3, 1.5), (3, 2))]; assert len(mid) == 8 and all(x["closed"] > .9 for x in mid)
    assert all(x["closed"] < .8 for x in r if (x["N"], x["T"]) == (2, 4))

def test_break():
    r = one("break"); f = lambda g: [x["per_place"] for x in r if x["kind"] == "alone" and x["g"] == g and x["L"] >= 9]; assert min(f(1.0)) > .3 and min(f(2.0)) > 2.2 and max(f(.1)) < .005
