"""Pass 12906 (Claude track): kappa's natural size and the kappa = 0 vacuum, Delta(27) and the X obstruction, minimal 650 estimate."""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_ir_focus_and_kappa0():
    k = J("toe_pass12906_kappa.json")
    assert 0.45 < k["ir_focus"]["kappa_star"] < 0.48 and 0.4 < k["ir_focus"]["kappa_pct"][1] < 0.47 and k["ir_focus"]["kappa_pct"][2] < 0.55
    f, z = k["scan_focus"], k["scan_kappa0"]
    assert f["n"] == 500 and z["n"] == 500 and z["vacua_rejected_zero_modes"] == 0
    assert 0.2 < min(f["frac"]) < 0.35 and min(z["frac"]) > 0.55 and min(z["F"]) > 0.4


def test_delta27_and_obstruction():
    out = subprocess.run([sys.executable, os.path.join(ROOT, "analysis", "toe_pass12906_d27.py")], capture_output=True, text=True, timeout=600)
    assert out.returncode == 0, out.stderr[-2000:]
    d = J("toe_pass12906_d27.json")
    assert d["delta27"]["n_assignments"] == 0
    o = d["obstruction"]
    assert o["giudice_masiero_passing"] == 0 and o["identity_2q10_eq_x"] and o["matter_free_passing"] == 0 and o["matter_free_max_harm"] <= 10 and o["matter_free_candidates"] > 100


def test_extra_higgs_cost():
    rows = J("toe_pass12906_d27.json")["extra_higgs"]["rows"]
    one = [r for r in rows if r["k"] == 1 and r["shift"] is not None]
    assert all(r["shift"] > 1.0 for r in one)


def test_650_estimate():
    e = J("toe_pass12906_e6_650.json")
    assert all(abs(x - 150) < 1e-6 for x in e["index_650"])
    assert abs(e["control"]["h650_zero"] - e["control"]["pass12904"]) < 1e-9
    s = e["scan"]; assert 0.2 < s["frac_lt_0p5"] < 0.32 and s["spearman"]["rho"] > 0.7


def test_status_note_exists():
    t = open(os.path.join(ROOT, "analysis", "HYBRID_STATUS_12906.md"), encoding="utf-8").read()
    assert "downgraded, not retired" in t and "63%" in t


def test_kappa0_orbifold_cooperate():
    o = J("toe_pass12906_orbifold.json")
    assert o["scan_kappa0"]["10"]["frac"][0] > 0.75 and o["scan_kappa0"]["10"]["F"] > 0.6 > o["scan_kappa0"]["1"]["F"]
    assert o["scan_focus"]["10"]["F"] < o["scan_focus"]["1"]["F"]
