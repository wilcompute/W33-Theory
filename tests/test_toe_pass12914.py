"""Pass 12914 (Claude track): gap haloscope requirement, literature range prior, A m_t factor grid, toponium vs direct M_t."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_haloscope_concept():
    h = J("toe_pass12914_round.json")["haloscope_concept"]
    pre = [r for r in h["rows"] if r["case"] == "pre-inflation"]
    assert all(2.0 < r["gain_beta_B_sqrtA"] < 2.7 for r in pre) and h["steps"] == 26


def test_range_and_mt_grid():
    d = J("toe_pass12914_round.json")
    assert abs(d["range_factor"]["MVV extended [1e-4, 1e-1]"] - 0.454) < 0.01
    g = d["A_mt_factor"]; assert 1.35 < min(v["dlog"] for v in g.values()) < max(v["dlog"] for v in g.values()) < 1.75


def test_axion_band_by_mt():
    c = J("toe_pass12914_round.json")["A_axion_by_Mt"]
    assert c["direct 172.56(31)"]["median"] < c["toponium 172.80(26)"]["median"]
    assert all(0.55 < v["any"] < 0.75 for v in c.values())


def test_ledger_sweep_enlarged():
    s = J("toe_ledger.json")["prior_sweep"]; assert s["n"] in (3888, 11664) and s["p16"] < 2.0 < s["p84"]  # sweep shifted by the B' radion charge (Pass 12941)
