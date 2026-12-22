import subprocess, sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_pass13077():
    r = subprocess.run([sys.executable, "-W", "ignore", str(ROOT / "analysis" / "toe_pass13077.py")], cwd=ROOT, capture_output=True, text=True, timeout=900)
    assert r.returncode == 0, r.stderr[-2000:]
    d = json.load(open(ROOT / "data/toe_pass13077.json"))
    assert d["condensate"]["control_found"] > 0 and d["condensate"]["n_dS"] > 0 and d["condensate"]["axion_stable"] > 0
    assert [a for a in d["audit"] if a["smooth_K3_bundle"]][0]["H0"] == 79
    assert all(v["agree"] for v in d["photon_jones"]["results"].values())
    assert d["photon_jones"]["register_dim_4strand"] == 5 and d["photon_jones"]["unitary"] and d["photon_jones"]["braid_relations"]
    assert d["modular"] == {"ST_order": 24, "clifford_order": 216, "R_order": 3}
