import glob, json, os, sys
import numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(R, "analysis"))
F = lambda p: [r for f in sorted(glob.glob(os.path.join(R, "data", "toe_pass13166_" + p))) for r in json.load(open(f))]
D = lambda n: json.load(open(os.path.join(R, "data", f"toe_pass13166_{n}.json")))


def test_table():
    t = D("law_table"); m = sorted(t["mutation"]); z = t["short_tetrahedron"][0]
    assert t["most_faithful"] == [z] and m[0] == .25 and m[1:5] == [.4375] * 4 and m[5] >= .6 and abs(np.polyval([1, -20, 44, 800, -2496], 16 * t["second_eigenvalue"])) < 1e-6  # close to, but not, sqrt(2/3)


def test_selection_counts():
    r = [x for x in F("law_random_20_*.json") if x["eps"] >= .2] + D("law_seeds")
    tet = D("law_table")["tetrahedra"]
    assert len(r) == 22 and sum(x["faithful"] for x in r) == 20 and all(x["winner"] in tet for x in r)
    assert all(x["faithful"] and x["final_share"] > .997 for x in D("law_cool")) and all(x["is_tetrahedron"] for x in D("law_odds"))


def test_rivals_take_it_back():
    r = F("rivals_theirs_*.json"); c = [sum(x["family"] == k for x in r) for k in ("SU(3)^3", "SU(6)xSU(2)", "SO(10)")]
    assert c == [1, 10, 5] and r[0]["lowest"] == [[.25, 1], [.25, 6], [.375, 12]]


def test_border():
    s = {x["eps"]: x["share"] for x in F("law_faithful_32_*.json")}; assert s[.8] > .3 and s[.85] < .05


def test_path():
    p = D("path"); assert p["colour_and_weak"] == 60 and p["are_the_paths"] is True
    q = sorted((a, b) for a, b, n in p["light"][0]["charges"] for _ in range(n))
    assert q == sorted([(6, "1/6"), (3, "-2/3"), (3, "1/3"), (3, "1/3"), (3, "-1/3"), (2, "1/2"), (2, "-1/2"), (2, "-1/2"), (1, "1"), (1, "0"), (1, "0")])
    assert abs(p["light"][0]["sin2"] - 3 / 8) < 1e-12


def test_record_floor():
    import toe_pass13166_record as m
    for w in (.01, 1, 30):
        for P in (.01, 1e-6): assert np.log(1 / (4 * P * (1 - P))) / 2 <= m.floor(w, P) + 1e-12 <= m.ruler(w, P)


def test_watch():
    r = D("watch")["rows"]; assert abs(r[0]["share"]) < .002 and .07 < r[-1]["share"] < .09 and r[0]["entangled_with_watch"] < .005 < .29 < r[0]["entangled_by_size"]


def test_clusters():
    r = D("clusters")["rows"]; assert sum(x["points"] for x in r) == 84 and all(4 < x["needed_over_seen"] < 7.5 for x in r) and min(x["lightest_particle_eV"]["three_known_neutrinos"] for x in r) > .45 * 2
