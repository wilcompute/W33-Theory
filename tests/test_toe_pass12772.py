"""Pass 12772."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", f"explore_pass12772_{n}.json")))
R, AM, MA = L("round"), L("amplify"), L("matter")


def test_kj_is_presentation_dependent():
    p = R["presentation"]
    assert p["rowspace_size"] == 80 and p["supports"] == 25 and p["unbalanceable"] == 25
    assert p["full_rowspace_s"] == [54] and 1 <= p["min_extra_weight_for_KJ16"] <= p["max_extra_weight_for_KJ16"] <= 30


def test_muon_decay_weak():
    m = R["muon_decay"]
    assert m["limits"]["gS_LR"] == 0.05 and m["reach_TeV_over_sqrt_C"]["scalar"] < 2


def test_portal_band():
    b = R["portal_fit"]["band_1sigma"]
    assert len(b) == 2 and -0.07 < b[0] < -0.04 and 0.04 < b[1] < 0.07


def test_amplification_flat_at_small_h():
    rs = [r for r in AM["rows"] if r["h"] == 0.1]
    assert max(abs(r["Z"] - 1) for r in rs) < 3e-3
    assert rs[-1]["two_qutrit_gates"] < rs[0]["two_qutrit_gates"] / 20


def test_matter_sector_splitting_quadratic_in_J():
    rows = {r["J"]: r for r in MA["rows"]}
    a, b = rows[0.001], rows[0.003]
    lift = lambda r: r["levels_minus_E0"][6] - r["levels_minus_E0"][1]
    ratio = lift(b) / lift(a)
    assert 7 < ratio < 11
    assert rows[0.0]["gap_9_10"] > 5


def test_g_scan_crossover():
    rows = {r["g"]: r for r in json.load(open(os.path.join(ROOT, "data", "explore_pass12772_gscan.json")))["rows"]}
    assert rows[3.0]["spread9"] < 0.05 * rows[3.0]["gap_9_10"]          # 9-sector cluster (topological)
    assert rows[1.0]["spread9"] < 0.5 * rows[1.0]["gap_9_10"]
    assert rows[0.3]["E1_E0"] > 0.8 * 12 * (12 / 49)                    # unique Higgs ground state
    assert abs(rows[0.0]["E1_E0"] - 12 * 12 / 49) < 0.01


def test_gauge_invariant_class():
    t = json.load(open(os.path.join(ROOT, "data", "explore_pass12772_tinker.json")))
    for pk in ("p3", "p5"):
        assert t[pk]["hypercharge_neutral_count"] == {"169/32": 4} or (t[pk]["hypercharge_neutral_count"]["169/32"] == 4
                                                                         and t[pk]["hypercharge_neutral_count"]["27/8"] == 0
                                                                         and t[pk]["hypercharge_neutral_count"]["49/12"] == 0)
        assert t[pk]["charged_count"]["169/32"] == 0
    assert t["gauge_invariant_supports_share_site"][0].startswith("L14")
    s = t["selective_deconfinement"]["by_cap"]["10.0"]
    assert 10 < s["min_gauge_invariant_KJ"] < 16


def test_amplification_erases_edge_dressing():
    r = {(x["h"], x["A"]): x for x in AM["rows"]}
    assert r[(0.3, 1)]["Z"] > 1.05 and all(abs(r[(0.3, A)]["Z"] - 1) < 0.015 for A in (4, 16, 64))
