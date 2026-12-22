import subprocess, sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_pass13079():
    r = subprocess.run([sys.executable, "-W", "ignore", str(ROOT / "analysis" / "toe_pass13079.py")], cwd=ROOT, capture_output=True, text=True, timeout=900)
    assert r.returncode == 0, r.stderr[-2000:]
    d = json.load(open(ROOT / "data/toe_pass13079.json"))
    assert all(x["excursion_over_MP"] > 1e80 for x in d["relaxation"])
    assert d["bp_Ftheory_K3xK3"]["log10_count"] < 120
    assert [x for x in d["bp"] if x["h21"] == 101][0]["L_needed"] == 185
    tb = [w for w in d["tanb"]["windows"] if w["factor"] == 3][0]["tanb"]
    assert 0.83 < tb[0] < 0.85 and 1.18 < tb[1] < 1.2
    assert not d["magic"]["FRF_clifford"]
    m = [g["M2_per_qubit"] for g in d["magic"]["golden"]]
    assert all(a < b for a, b in zip(m, m[1:])) and max(m) < 0.3
