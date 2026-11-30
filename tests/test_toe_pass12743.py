"""Pass 12743."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "explore_pass12743_round.json")))


def test_budget_axion_fraction_range():
    lo, hi = D["budget"]["axion_fraction_range"]
    assert 0.3 < lo < 0.4 and hi > 2


def test_growth_kills_merger_keeps_bprime():
    rows = D["growth"]["rows"]
    assert all(r["dchi2_total_vs_LCDM"] > 0 for r in rows if r["model"].startswith("merger"))
    assert min(r["dchi2_total_vs_LCDM"] for r in rows if r["model"].startswith("B'")) < -2


def test_varying_alpha_bounds_and_ksvz_leak():
    v = D["varying_constants"]
    assert max(v["bounds_dlnalpha_dphi"].values()) < 1e-4 < min(v["ksvz_threshold_leak"].values())


def test_ternary_per_joule():
    r = {x["R"]: x for x in D["ternary_per_joule"]["rows"]}
    assert r[0.25]["PAM2_dB"] - r[0.25]["shannon_dB"] < 0.1
    assert r[1.0]["PAM2_dB"] is None and r[1.0]["PAM3_dB"] - r[1.0]["PAM4_dB"] < 0.3
