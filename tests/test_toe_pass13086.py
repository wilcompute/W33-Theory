import subprocess, sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_pass13086():
    r = subprocess.run([sys.executable, "-W", "ignore", str(ROOT / "analysis" / "toe_pass13086.py")], cwd=ROOT, capture_output=True, text=True, timeout=900)
    assert r.returncode == 0, r.stderr[-2000:]
    d = json.load(open(ROOT / "data/toe_pass13086.json"))
    assert d["monads"]["hits"] == [] and d["monads"]["reach"]["rank2_deg3"] < 94
    assert d["brane_u1"]["B_estimate"] < 0.05
    assert d["potts"]["spins_match"] and d["potts"]["unitary"] and abs(d["potts"]["c_mod8"] - 0.8) < 1e-6
    assert d["potts_group"]["order"] == 1440 and d["potts_group"]["T_order"] == 15
    assert abs(d["susy_spectrum"]["nearest"]["eps (0.2) -> eps' (1.2)"] - 1.2) < 0.05
