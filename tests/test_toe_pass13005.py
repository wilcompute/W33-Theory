import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass13005_{n}.json")))
def test_race(): r = load("race"); assert r["|Vus| = sqrt(md/ms)  (Gatto-Sartori-Tonin)"]["bf"] > 10 * r["CP2 flux"]["bf"]
def test_quarks_alone(): d = load("quarkonly_12"); assert d["loops ninety"]["chi2"] < 13 < d["loops flux"]["chi2"]
def test_all_rules_give_similar_gamma(): assert all(55 < load(f"quark_{i}")[n]["gamma"][0] < 70 for i in (0, 3, 4, 8, 11, 12) for n in ("ninety", "democratic", "flux"))
def test_phases_repair(): b = load("phase_3_both")[0]; assert b[0] < 10 and 220 < b[1] < 255 and 63 < b[2] < 67
def test_delta_sum_link():
    for l in ("3", "12", "12pair"): d = load(f"pull_{l}"); assert min(d[k][0] for k in ("60", "90", "120", "150")) > 15 and d["180"][2] > 100 and d["270"][2] < 65
