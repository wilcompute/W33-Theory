import subprocess, sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_pass13088():
    r = subprocess.run([sys.executable, "-W", "ignore", str(ROOT / "analysis" / "toe_pass13088.py")], cwd=ROOT, capture_output=True, text=True, timeout=600)
    assert r.returncode == 0, r.stderr[-2000:]
    d = json.load(open(ROOT / "data/toe_pass13088.json"))
    assert d["brane_moduli"]["deformations"] == 49
    assert 0.4e-9 < d["axion"]["m_eV"] < 120e-9
    assert d["isocurvature"]["r_max"] < 1e-10
    assert abs(d["design"][0]["D2"] - 10.854) < 0.01 and all(x["golden"] for x in d["design"][:4])
    assert d["light"]["one_loop"] / d["light"]["ratio"] > 1000
