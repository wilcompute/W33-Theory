import subprocess, sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_pass13084():
    r = subprocess.run([sys.executable, "-W", "ignore", str(ROOT / "analysis" / "toe_pass13084.py")], cwd=ROOT, capture_output=True, text=True, timeout=900)
    assert r.returncode == 0, r.stderr[-2000:]
    d = json.load(open(ROOT / "data/toe_pass13084.json"))
    assert not d["so4"]["fits"]
    x = d["spectrum"]["20"] if "20" in d["spectrum"] else d["spectrum"][20]
    assert abs(x[2] - 0.075) < 0.005 and abs(x[4] - 0.2) < 0.005
    assert d["spin2_complex"]["traceless"] and d["spin2_complex"]["residual"] < 1e-9
    assert abs(d["small_rings"]["Fibonacci_[4, 6, 8]"]["c"] - 0.7) < 0.01 and abs(d["small_rings"]["Ising_[4, 6, 8]"]["c"] - 0.5) < 0.01
