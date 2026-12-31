import glob, json, os, sys
A = os.path.join(os.path.dirname(__file__), "..", "analysis"); D = os.path.join(A, "..", "data"); sys.path.insert(0, A)
J = lambda n: [r for p in glob.glob(os.path.join(D, "toe_pass13169_" + n + ".json")) for r in json.load(open(p))]
one = lambda n: json.load(open(os.path.join(D, "toe_pass13169_" + n + ".json")))

def test_family_tree():
    r = {tuple(x["short_long"]): x for x in one("tree")["oldest_split_only"]}
    assert r[(6, 4)]["winner"] == "SU(3)^3" and r[(4, 6)]["winner"] == "SO(10)" and r[(6, 4)]["chance"] == .5 and r[(6, 4)]["change"] < r[(4, 6)]["change"]

def test_two_witnesses_are_the_square():
    from itertools import product
    hands = [0, 0, 0, 1, 1, 2, 0]; n = {v: hands.count(v) for v in set(hands)}; c = {v: sum(a == b == v for a, b in product(hands, repeat=2)) for v in n}
    assert c == {v: k * k for v, k in n.items()}

def test_asked_once():
    from toe_pass13169_once import run
    assert run(2, 4, 6, 60, 7, .0005)["around"] > .8 and run(2, 3, 12, 300, 7, .0005)["around"] < .4 and run(2, 3, 12, 150, 7, .0005, 3)["around"] > .8

def test_light():
    r = J("light_U1_4_*"); assert all(q["around"] < .1 for q in r if q["witnesses"] == 2) and all(q["around"] > .25 for q in r if q["witnesses"] == 4 and q["sharp"] >= 5)

def test_elements_that_stay():
    e = one("hold")["elements_that_stay"]; assert e["odd"] > 90 and e["even_list"] == [0]

def test_world():
    t = [r for r in J("world_0.5_length_*") if not r["apart"]] if all("apart" in r for r in J("world_0.5_length_*")) else [r for r in J("world_0.5_length_*") if not r.get("apart")]
    assert len(t) == 12 and all(r["alive"] > .9 for r in t) and sum(r["tetrahedron"] for r in t) == 1

def test_only_colour_and_weak_live_in_the_tetrahedron():
    r = [x for x in one("inside") if x["family"] == "SU(3)^3" and x["kept"] == 6]; assert len(r) == 1 and (r[0]["colour_weak"], r[0]["su4"]) == (12, 0)

def test_two_questions():
    r = J("world_0.5_length_*_apart"); assert len(r) == 12 and all(x["small_law"] == "A2+A1" for x in r) and sum(x["tetrahedron"] for x in r) == 7
