import json, pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_pass13091():
    r = subprocess.run([sys.executable, "-W", "ignore", "analysis/toe_pass13091.py"], cwd=ROOT, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr[-2000:]
    d = json.load(open(ROOT / "data/toe_pass13091.json"))
    assert d["A"]["control"] == [1, 1, 1]
    for k, v in d["A"]["scan"].items():
        assert v["dS"] == 0 or v["m32"][0] > 1e12, k
    assert d["B"]["f_hid_chosen"] < 0 and d["B"]["n_ok"] == 5
    assert d["E"]["violations"] == 0 and all(n % 2 for n in d["E"]["families"]) and not d["E"]["su5_three"]
