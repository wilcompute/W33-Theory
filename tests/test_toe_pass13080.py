import subprocess, sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_pass13080():
    r = subprocess.run([sys.executable, "-W", "ignore", str(ROOT / "analysis" / "toe_pass13080.py")], cwd=ROOT, capture_output=True, text=True, timeout=900)
    assert r.returncode == 0, r.stderr[-2000:]
    d = json.load(open(ROOT / "data/toe_pass13080.json"))
    assert [(s["base"], s["eta"], s["lam"]) for s in d["fmw"]] == [("F1", "8S+9E", "3/2")]
    assert d["fibre"]["torsion3"] == 9 and d["fibre"]["rotation_fixed"] == 3 and d["fibre"]["h0_3c1"] == 49
    assert d["two_photon"]["fit"]["7"][1] and not d["two_photon"]["fit"]["8"][1]
    assert abs(d["stops"]["windows"][0][1] - 1.249) < 0.01
    assert d["stringnet"][0]["T_lower"] < d["stringnet"][0]["T_upper"]
