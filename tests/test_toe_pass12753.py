"""Pass 12753."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12753_round.json")))


def test_hypercharge_does_not_rescue_as():
    rows = {round(r["Yq"], 3): r for r in R["hypercharge_variants"]["rows"]}
    top = rows[round(1 / 6, 3)]["as_roots"]
    assert len(top) == 1 and top[0]["y_low"] > 0.8 and top[0]["lam_MPl"] < -0.1
    assert all(not r["as_roots"] for k, r in rows.items() if k != round(1 / 6, 3))


def test_two_loop_lock_robust():
    t = R["two_loop_fp"]
    assert abs(t["lock_roots"][0] - t["full_roots"][0]) < 1e-4


def test_jlms_exact():
    for r in R["jlms"]["rows"]:
        assert abs(r["dKA"] - r["dKbulk"]) < 1e-3 * max(1, abs(r["dKbulk"]))


def test_fcc_published_reach():
    rows = R["fcc_published"]["rows"]
    ok = [r for r in rows if r["reading"] == "tZ(nu nu) only" and r["syst"] == 0.05 and r["dy"] < 0.017]
    assert ok and max(r["M"] for r in ok) <= 2000
