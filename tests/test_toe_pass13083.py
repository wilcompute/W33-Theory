import subprocess, sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_pass13083():
    r = subprocess.run([sys.executable, "-W", "ignore", str(ROOT / "analysis" / "toe_pass13083.py")], cwd=ROOT, capture_output=True, text=True, timeout=900)
    assert r.returncode == 0, r.stderr[-2000:]
    d = json.load(open(ROOT / "data/toe_pass13083.json"))
    assert abs(d["golden_ring"]["Ising control"]["c"] - 0.5) < 0.005 and abs(d["golden_ring"]["Fibonacci"]["c"] - 0.7) < 0.005
    assert all(a == b for a, b in d["embeddings"].values())
    assert d["fivebrane_free"] == []
    assert d["su2_yukawa"]["sum_rule_dev"] < 1e-10 and d["su2_yukawa"]["data_ratio"] > 500
    L = {r_["base"]: r_["L_needed"] for r_ in d["landscape"]}
    assert L["F1"] == 65 and L["dP8"] > 1000
