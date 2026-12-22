import subprocess, sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_pass13090():
    r = subprocess.run([sys.executable, "-W", "ignore", str(ROOT / "analysis" / "toe_pass13090.py")], cwd=ROOT, capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stderr[-2000:]
    d = json.load(open(ROOT / "data/toe_pass13090.json"))
    assert d["Gamma"]["all_trivial"] and d["Gamma"]["minimal_monopole_dirac"] == 1
    Ns = {N for _, N, _ in d["octonion_family"]["unique"]}
    assert Ns == {2, 3, 4}
    assert not d["J3O"]["consistent_with_model"]
    assert all(0.955 < x["ns"] < 0.965 for x in d["inflation"] if x["model"].startswith("exponential"))
