import subprocess, sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_pass13078():
    r = subprocess.run([sys.executable, "-W", "ignore", str(ROOT / "analysis" / "toe_pass13078.py")], cwd=ROOT, capture_output=True, text=True, timeout=900)
    assert r.returncode == 0, r.stderr[-2000:]
    d = json.load(open(ROOT / "data/toe_pass13078.json"))
    assert d["discretuum"]["N_at_t1e6"] < 1e61
    c = d["U1prime"]["chosen"]
    assert (c["n27_charge1"], c["n27_charge_minus2"]) == (7, 2) and d["U1prime"]["f2"] == "-3" and d["U1prime"]["idx10"] == "-27"
    assert d["spectrum"]["near_mu0"] >= 1
    assert all(l["rebuild_ok"] for l in d["photon_layout"]["layout"])
    assert d["golden_chain"]["three_local"] and d["golden_chain"]["dims"][:5] == [2, 3, 5, 8, 13]
