import json, os
H = os.path.dirname(__file__); D = os.path.join(H, "..", "data")
one = lambda n: json.load(open(os.path.join(D, "toe_pass13177_" + n + ".json")))

def test_ten_pairs_ten_numbers():
    q = one("five"); assert q["rank"] == 10 and q["jacobian"] != 0 and q["trees"] == 125 and q["det_plus"] == ["256"] and q["det_minus"] == ["256"] and q["lapse_and_shift"] and q["space_is_edges_minus_spread"]
    assert all(abs(a - b) < 1e-5 for _, a, b in q["any_dimension"]) and all(r["l_range"] for r in q["rates"])

def test_tree_count_of_a_history():
    q = one("history"); assert all(.77 < x["explained"] < .81 and x["coefficient"] < 0 and x["coordinate_waves"] > .02 for x in q.values())
    r = one("regulated"); assert all(.94 < x["explained"] and .95 < x["coefficient"] / x["predicted"] < 1.31 for x in r)

def test_step_without_fit_and_charges():
    q = one("clock"); assert q["fixed"]["chi2"] < 16 and [k for k in q["fixed"]["tails"] if q["fixed"]["tails"][k] < .1] == ["bt"] and q["part_of_plane"] < .03
    b = min(v[0] for v in q["own"].values()); assert b > 40 and sum(x < b for x in q["shuffled"]) == 22

def test_what_chooses_our_law():
    h = one("heights"); assert all(x["left"] != 12 for x in h if x["g"] == 0) and sum(x["left"] == 12 for x in h) == 1
    w = one("window"); assert all(1.04 < x["high"] / x["low"] < 1.23 for x in w["window"]) and all(x["left"] == 12 for x in w["matter"])
    r = one("split")["runs"]; s = [x for x in r if x["al"] == .3 and x["sea"] == 0 and x["x"] in (.6, .8, .9, 1.1)]; assert all(x["left"] == [12] and x["lowest_hits"] == 16 and len(x["side"]) == 2 for x in s)

def test_gravity_sign():
    assert one("split")["gravity"]["E6 with partners, n families: 3(27n-78)"][:3] == [-153, -72, 9]

def test_every_section_is_printed():
    P = os.path.join(H, "..", "papers", "life"); t = open(os.path.join(P, "life.tex"), encoding="utf-8").read()
    for f in os.listdir(os.path.join(P, "sections")):
        if f.startswith("08"): assert t.count("\\input{sections/" + f[:-4] + "}") == 1, f
