"""Pass 12785."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_soft_rk_photon_then_gap():
    S = {r["K"]: r["omega_over_s2"] for r in L("explore_pass12785_sma.json")}
    for K in (0.0, 0.5, 1.0, 1.4):
        v = S[K]; assert max(v) / min(v) < 1.4                       # omega ~ q^2 inside the Coulomb window
    assert 0.3 < S[0.0][1] < 0.42 and S[1.4][1] > S[1.0][1] > S[0.0][1]
    assert S[1.6][0] > 3 * S[1.6][-1] and S[2.0][0] > 5 * S[2.0][-1]  # gapped above K_c


def test_two_loop_moves_vR_to_mu0():
    T = L("explore_pass12785_lr2loop.json")
    assert 2e10 < T["two_loop_SM"]["v_R"] < 3.5e10 and T["two_loop_SM"]["tau_p_years"] < 2.4e34 < T["one_loop"]["tau_p_years"]
