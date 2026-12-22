import subprocess, sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_pass13081():
    r = subprocess.run([sys.executable, "-W", "ignore", str(ROOT / "analysis" / "toe_pass13081.py")], cwd=ROOT, capture_output=True, text=True, timeout=600)
    assert r.returncode == 0, r.stderr[-2000:]
    d = json.load(open(ROOT / "data/toe_pass13081.json"))
    assert d["torsion"]["fundamentals"] == 0 and (d["torsion"]["h11"], d["torsion"]["h21"]) == (5, 101) and d["torsion"]["weierstrass"] == 51
    assert d["hidden"]["principal_index"] == "28" and len(d["hidden_constructions"]) == 4
    assert d["cover"]["matter_curve"] == "2S"
    assert d["texture"]["circular_rank1"] and abs(d["texture"]["pole_ratio"] - 1.1106) < 1e-3
