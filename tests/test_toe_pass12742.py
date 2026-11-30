"""Pass 12742."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "explore_pass12742_round.json")))


def test_stream_asymmetry_grows_with_eps_and_desi_points_sit_below():
    s = D["stream_sim"]
    assert s["runs"][-1]["ratio"] < s["runs"][0]["ratio"] - 0.2
    assert s["eps_star_25pct"] > 0.05
    assert all(c["eps_partial"] < s["eps_star_25pct"] for c in s["cases"].values())


def test_geometric_axion_fits_desi():
    g = {r["k"]: r for r in D["geometric_axion"]["rows"]}
    assert g[7]["chi2"] < 4 < D["geometric_axion"]["chi2_LCDM"] and g[7]["eps_stream"] < g[1]["eps_stream"]


def test_ksvz_window_lowers_hybrid():
    assert D["ksvz_quark"]["evidence_hybrid_axino"] < 0.006 and D["ksvz_quark"]["relic"][-1]["omega_h2"] > 1


def test_mesogenesis_floor():
    assert 0.15 < D["mesogenesis_share"]["f_meso_min"] < 0.25


def test_coded_ternary_band():
    lo, hi = D["coded_ternary"]["band_L3_dB"]
    assert 0 < lo < hi < 12
