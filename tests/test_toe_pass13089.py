import subprocess, sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_pass13089():
    r = subprocess.run([sys.executable, "-W", "ignore", str(ROOT / "analysis" / "toe_pass13089.py")], cwd=ROOT, capture_output=True, text=True, timeout=600)
    assert r.returncode == 0, r.stderr[-2000:]
    d = json.load(open(ROOT / "data/toe_pass13089.json"))
    assert 0.3 < d["one_loop"]["c_needed"] < 0.4
    assert all(x["ok_iso"] and x["ok_KL"] for x in d["inflation"])
    assert d["global_form"]["Z6_trivial"] and d["global_form"]["monopole_min"]["Z6"] == 1
    assert {"yL": "-1/2", "yQ": "1/6", "yd": "1/3", "ye": "1", "yu": "-2/3"} in d["hypercharge"]
    assert d["furey"] == {"0": 1, "1/3": 3, "2/3": 3, "1": 1}
    assert d["G2_SU3_Potts"]["c_ok"]
