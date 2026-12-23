import json, os, sys
R = os.path.join(os.path.dirname(__file__), ".."); sys.path[:0] = [os.path.join(R, "analysis"), os.path.join(R, "papers", "toe")]
import toe_pass13103_ideas as I
D = json.load(open(os.path.join(R, "research", "flavour_check", "two_loop.json")))
def get(run, tag="", sign=-1): return [o for o in D["runs"] if (o["run"], o["tag"], o["sign"]) == (run, tag, sign)]
def test_sm_matrix(): assert max(abs(x - y) for a, b in zip(D["sm"][1], [[-26, 4.5, 1.1], [12, 35 / 6, .9], [8.8, 2.7, 3.98]]) for x, y in zip(a, b)) < 1e-9
def test_steps(): assert 5 < min(o["chi2"] for o in get("two", "2pi")) < 7.5 and all(o["chi2"] < 4 for o in get("two"))
def test_tau(): assert .81 < get("two")[0]["k"] < .84 < .87 < get("twoPS")[0]["k"] < .9
def test_charges(): a = I.anomalies(); assert a["colour"] == a["weak"] == 0 and a["gravity"] % 6 and I.texture()["33"]["ratio"] > 200
def test_geometry(): assert all(5 < g["over_MX"] < 7 for g in I.geometry())
def test_ledger():
    import build; assert build.check() == []
