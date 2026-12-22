import subprocess, sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_pass13087():
    r = subprocess.run([sys.executable, "-W", "ignore", str(ROOT / "analysis" / "toe_pass13087.py")], cwd=ROOT, capture_output=True, text=True, timeout=900)
    assert r.returncode == 0, r.stderr[-2000:]
    d = json.load(open(ROOT / "data/toe_pass13087.json"))
    assert len(d["absorb"]) == 20 and min(s["base_genus"] for s in d["absorb"] if isinstance(s["base_genus"], int)) == 24
    assert 28 < d["vacua"]["t_quality"] < 29
    q = d["quantum_groups"]
    assert not q["2"]["infinite"] and not q["4"]["infinite"] and q["3"]["infinite"]
    assert d["design"][0]["theory"] in ("Fib x Z3", "SU(3)_2") and abs(d["design"][0]["D2"] - 10.854) < 0.01
    assert d["susy_ratio"]["14"]["ratio"] > 5.8
