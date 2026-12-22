import subprocess, sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_pass13082():
    r = subprocess.run([sys.executable, "-W", "ignore", str(ROOT / "analysis" / "toe_pass13082.py")], cwd=ROOT, capture_output=True, text=True, timeout=600)
    assert r.returncode == 0, r.stderr[-2000:]
    d = json.load(open(ROOT / "data/toe_pass13082.json"))
    f1 = {c["eta"]: c for c in d["covers"] if c.get("base") == "F1"}
    assert f1["7S+9E"]["smooth_reduced"] and f1["6S+10E"]["smooth_reduced"] and not f1["8S+9E"]["smooth_reduced"]
    assert all(c["three"] for c in d["covers"] if c["base"].startswith("dP"))
    assert 0.9 < d["fn"]["median"] < 1.15 and d["fn"]["p_measured_or_further"] > 0.5
    assert d["target7"]["agrees"] and d["target7"]["crossing"] == 2
    assert len(d["hidden_corrected"]) == 12
