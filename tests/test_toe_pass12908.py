"""Pass 12908 (Claude track): FCC-hh precision, B' audit, A vs hybrid-axion, bulk kappa, Z2^k DW extension."""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_ledger_script_and_bprime_audit():
    out = subprocess.run([sys.executable, os.path.join(ROOT, "analysis", "toe_pass12908_ledger.py")], capture_output=True, text=True, timeout=900)
    assert out.returncode == 0, out.stderr[-2000:]
    b = J("toe_pass12908_ledger.json")["Bprime_audit"]
    assert 0.040 < abs(b["dy_dMt_172p80"]) < 0.048 and 0.40 < b["m_psi_share"][0] < 0.42 and 0.58 < b["m_psi_share"][1] < 0.62
    assert 0.020 < b["evidence"][0] < b["evidence"][1] < 0.036


def test_fcc_systematics_curve():
    f = J("toe_pass12908_ledger.json")["fcc"]
    r = {(x["M_VL"], x["syst"], x["truth"]): x["BF"] for x in f["rows"]}
    assert r[(2200.0, 0.02, "hybrid")] > 1e4 and 3 < r[(2200.0, 0.08, "hybrid")] < 10 and r[(3000.0, 0.05, "hybrid")] > 30
    assert f["needed"]["axion, M_VL = 2.2 TeV"]["max_syst_hybrid_true"] == 0.05


def test_kappa_bulk_and_axion():
    d = J("toe_pass12908_ledger.json")
    assert all(v["bulk_brane_cubic"] < 0.006 for v in d["kappa_bulk"].values())
    assert 15 < d["A_vs_hybrid_axion"]["hybrid + axion"]["m_a_ueV_post_no_strings"] < 20


def test_zk_no_go():
    z = J("toe_pass12908_zk.json")
    assert z["total_passing"] == 0 and len(z["groups"]) == 9
    c = z["groups"]["Z2xZ2xZ10"]; assert c["ge11_noX"] > 0 and c["max_noX"] >= 11 > c["max_X"]
