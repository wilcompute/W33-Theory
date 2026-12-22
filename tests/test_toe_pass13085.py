import subprocess, sys, json, pathlib, math
ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_pass13085():
    r = subprocess.run([sys.executable, "-W", "ignore", str(ROOT / "analysis" / "toe_pass13085.py")], cwd=ROOT, capture_output=True, text=True, timeout=600)
    assert r.returncode == 0, r.stderr[-2000:]
    d = json.load(open(ROOT / "data/toe_pass13085.json"))
    assert d["dark_radiation"]["thermal_100"] > 5
    assert d["fivebrane_free"] == []
    assert all(a["ImT_flat"] and sum(e > 0 for e in a["eig"]) == 3 for a in d["audit4"])
    phi = (1 + 5 ** 0.5) / 2
    assert abs(d["photon4"]["E0"] + 2 * phi * phi) < 1e-9 and d["photon4"]["modes"] == 14
