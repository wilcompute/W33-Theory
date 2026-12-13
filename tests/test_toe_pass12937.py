"""Pass 12937 (Claude track): string realisation and the A quality charge."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12937_round.json")))


def test_gs_quality_and_band():
    assert 25 < D["GS_quality_Ms_3e+14"]["alpha_A_inv_min"] < 30
    m = [v["m_a_ueV"] for v in D["GS_axion"].values()]
    assert 60 < min(m) < 100 and 400 < max(m) < 600


def test_lvs_recurrence_and_moduli():
    u = D["lvs"]["1.0"]["unseq"]
    assert abs(u["M_s"] - (2.435e18 * 3.33e10) ** 0.5) / u["M_s"] < 1e-6 and 0.05 < u["T_decay"] < 5


def test_quality_factor_recorded():
    # Pass 12937 recorded a 0.3-1.0 quality charge for A; Pass 12938 reverted it in the ledger (strong CP is not credited by convention)
    assert D["A_quality_factor"] == [0.3, 1.0]
