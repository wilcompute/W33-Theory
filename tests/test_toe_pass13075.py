import subprocess, sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]


def run(name):
    r = subprocess.run([sys.executable, str(ROOT / "analysis" / name)], cwd=ROOT, capture_output=True, text=True, timeout=600)
    assert r.returncode == 0, r.stderr
    return r.stdout


def test_bundles():
    out = run("toe_pass13075_bundles.py")
    assert out.count("True") >= 5
    d = json.load(open(ROOT / "data/toe_pass13075_bundles.json"))
    assert all(c["ok"] for c in d["controls"])
    ok = [r for r in d["fib_scan"] if r["six_delta"] and float(eval(r["n26"])) >= 0]
    assert {(r["k1"], r["k2"]) for r in ok} == {(16, 8), (17, 7)}
    assert not any(r["nine_families"] and float(eval(r["n26"])) >= 0 for r in d["fib_scan"])


def test_cone():
    run("toe_pass13075_cone.py")
    d = json.load(open(ROOT / "data/toe_pass13075_cone.json"))
    for v in d["directions"].values():
        assert abs(v["acoustic_per_shift"] - 2 ** -0.5) < 1e-4
        assert v["ratio"] < 0.8
    assert abs(d["directions"]["100"]["cone_per_shift"] - 1) < 1e-9


def test_more():
    out = run("toe_pass13075_more.py")
    assert "chi = 2" in out and "AdS" in out
    d = json.load(open(ROOT / "data/toe_pass13075_more.json"))
    assert abs(d["newton"]["cell_volume"] - 32) < 1e-9
    assert abs(d["newton"]["tau_over_tP"] - 3.6508) < 1e-3
