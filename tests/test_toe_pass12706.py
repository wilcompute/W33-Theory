"""Pass 12706."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12706_round.json"), encoding="utf-8"))


def test_e6_goldstone_count_everywhere():
    rows = D["e6_650_78_mass_matrix"]["rows"]
    assert len(rows) > 30
    assert all(r["gold"] == 78 - r["unbroken"] and r["grad"] < 1e-10 for r in rows)
    assert any(r["unbroken"] == 46 and r["extra"] == 0 for r in rows)


def test_e6_QU_only_vacua_have_no_leftovers():
    m = D["e6_650_78_mass_matrix"]
    qu = [r for r in m["rows"] if r["QU_only"]]
    assert m["n_QU_only"] == len(qu) > 0
    assert all(r["extra"] == 0 and r["zero"] == r["gold"] for r in qu)
    gaps = sorted(r["gap"] for r in qu)
    assert sum(g > 1e-4 for g in gaps) >= len(gaps) - 2      # two accidental near-degenerate points (light 3-state multiplet ~4e-6)
    assert gaps[len(gaps) // 2] > 1e-3


def test_A_low_energy():
    s = D["A_low_energy"]["scan"]
    ok, prior = s["|eta_B| >= obs"], s["prior"]
    assert ok["frac_cos_alpha_pos"] - 0.5 > 5 * ok["sigma_binomial"]
    assert abs(ok["frac_cos_delta_pos"] - 0.5) < 3 * ok["sigma_binomial"]
    lo, _, hi = ok["mbb_meV_2p5_50_97p5"]
    assert 1.3 < lo < 1.6 and 3.5 < hi < 3.8 and abs(hi - prior["mbb_meV_2p5_50_97p5"][2]) < 0.05
    assert abs(D["A_low_energy"]["sum_mnu_meV"] - 58.6) < 0.5
