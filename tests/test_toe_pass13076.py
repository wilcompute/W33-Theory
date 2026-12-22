import subprocess, sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]


def run(name):
    r = subprocess.run([sys.executable, str(ROOT / "analysis" / name)], cwd=ROOT, capture_output=True, text=True, timeout=900)
    assert r.returncode == 0, r.stderr
    return r.stdout


def test_content():
    run("toe_pass13076_content.py")
    d = json.load(open(ROOT / "data/toe_pass13076_content.json"))
    assert d["pass13061_split"]["instanton_total"] == 26
    assert d["E6xF4"]["positivity_count"] > 0 and d["E6xF4"]["neutral"] == 79
    assert any(r["second"] == "G2" and r["k2"] == 9 and r["n5"] == 0 for r in d["realisations"])


def test_dyn():
    out = run("toe_pass13076_dyn.py")
    assert "number of dS-admitting sets: 0" in out
    d = json.load(open(ROOT / "data/toe_pass13076_dyn.json"))
    c = d["dilaton"]["controls"]
    assert c["radion"] and c["decoupled"] and not c["all_positive"] and c["direct_spot_dS"] == 0
    s = d["walk_bands"]["acoustic_signed"]
    assert len(s) == 2 and s[0] * s[1] < 0
