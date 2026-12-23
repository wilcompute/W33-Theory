import json, math, os, sys
R = os.path.join(os.path.dirname(__file__), ".."); sys.path[:0] = [os.path.join(R, "analysis"), os.path.join(R, "papers", "toe")]
import toe_pass13104_ideas as I
D = json.load(open(os.path.join(R, "research", "flavour_check", "entries.json")))
def get(mu=(1, 1, 1), tag="", y=1.): return next(o for o in D if (tuple(o["mu"]), o["tag"], o["yukawa"]) == (tuple(mu), tag, y))
def test_mu(): assert get((0, 0, 1))["chi2"] < 4 and get((0, 0, 0))["chi2"] > 500 and get((0, 1, 0))["chi2"] > 500
def test_a3(): o = get(tag="2pi"); assert abs(abs(o["a"][2]) - 2 * math.exp(-2 * math.pi / 3)) < o["a_err"][2] and get(tag="2pi a3")["npar"] == 7 and get(tag="2pi a3")["chi2"] < 3.5
def test_chance(): c = [v["chance_any_of_4"] for v in I.nome().values()]; assert .02 < min(c) and .3 < max(c)
def test_flux(): assert all(I.flux(n) < 1 for n in (.1, .3, .5))
def test_yukawa(): assert max(abs(get(tag="2pi", y=y)["chi2"] - get(tag="2pi")["chi2"]) for y in (.985, 1.015)) < .2
def test_ledger():
    import build; assert build.check() == []
