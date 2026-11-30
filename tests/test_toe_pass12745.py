"""Pass 12745."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "explore_pass12745_round.json")))


def _lcdm():
    return [r for r in D["anchored_real"]["rows"] if r["model"] == "LCDM"][0]


def test_real_data_bprime_beats_lcdm():
    assert D["anchored_real"]["best"]["chi2"] < _lcdm()["chi2"] - 10


def test_large_b2f_fails_with_real_data():
    rows = [r for r in D["anchored_real"]["rows"] if r["model"] == "B'" and r["b2f"] >= 0.008]
    assert rows and all(r["chi2"] > _lcdm()["chi2"] for r in rows)


def test_anchored_growth_is_suppressed():
    p = D["growth_predictions"]["rows"][0]
    assert p["sigma8_ratio"] < 1 and p["lensing_amp_ratio"] < 1 and p["fs8"][0]["fs8_ratio"] < 0.99


def test_pre_inflation_A_tuning():
    a = D["pre_inflation_A"]
    assert a["theta_over_pi"] > 0.98 and a["H_I_max_GeV"] < 1e7


def test_profiled_omega_m_keeps_preference():
    F = json.load(open(os.path.join(ROOT, "data", "explore_pass12745_floatwm.json")))
    assert all(v["dchi2_vs_LCDM"] < -10 for k, v in F["profiled"].items() if k != "LCDM")
    assert min(g["d_growth_total"] for g in F["growth"]) < 0 < max(g["d_lens"] for g in F["growth"])
