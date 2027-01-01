import glob, json, os
D = os.path.join(os.path.dirname(__file__), "..", "data")
one = lambda n: json.load(open(os.path.join(D, "toe_pass13176_" + n + ".json")))

def test_depths():
    r = one("depth")["ranking"]; assert len(r) == 16 and r[0]["n"] == [2, 1, 0] and r[0]["twist"] and r[0]["chi2"] < 24
    assert min(x["chi2"] for x in r if not x["twist"]) > 60 and min(x["chi2"] for x in r if x["n"] == [0, 0, 0]) > 1000

def test_two_heights_and_conflict():
    q = one("depth2"); t = q["best"]["table"]; assert q["best"]["s"] == .75 and [k for k in t if t[k][4] < .1] == ["bt"] and t["bt"][4] > .05
    g = {x["s"]: x["chi2"] for x in q["grid"] if x["n"] == [2, 1, 0]}; assert g[.75] < 16 and min(g[s] for s in g if s >= 3) > 55 and q["clock"]["1/3"]["chi2"] > 100

def test_six_equal_six():
    q = one("six"); assert q["six"] == q["rays"] and len(q["six"]) == 6 and [0, 0] in q["shift"]
    e = {k: min(r["energy"] for r in q["rows"] if r["set"] == k) for k in ("six", "three", "rest")}; assert e["three"] < e["six"] < e["rest"]

def test_empty_space_never_ours():
    r = one("sea"); assert len(r) == 42 and {x["left"] for x in r} == {15, 16} and all(x["size"] == .3 and x["y"] <= .2 for x in r if x["left"] == 15)

def test_proton():
    r = one("scales")["A"]; ok = [x for x in r if x["tau"] > 2.4e34]; assert len(r) == 18 and len(ok) == 8 and sum(x["tau"] < 8e34 for x in ok) == 4 and all(.005 < x["m3_eV"] < .06 for x in ok)

def test_colour_links():
    R = [json.load(open(p)) for p in glob.glob(os.path.join(D, "toe_pass13176_su3_5.7_*.json"))]; o = {(x["K"], x["L"], x["start"]): x["order"] for x in R}
    assert o[1, 6, "cold"] < .5 * o[1, 4, "cold"] and o[1.5, 6, "cold"] > .9 * o[1.5, 4, "cold"] and o[2, 6, "cold"] > .5 and all(abs(o[K, 6, "hot"] - o[K, 6, "cold"]) < .03 for K in (1, 1.5, 2))
    z = next(x for x in R if x["K"] == 2 and x["L"] == 6 and x["start"] == "cold")["sizes"]; assert z[0] > 2 and z[1] < .5
