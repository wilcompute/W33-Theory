"""Pass 12952 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12952_round.json")))


def test_uv_principles():
    u = D["uv_principles"]
    assert abs(u["finite SU(5) 8/5"]["Mt_pred"] - 172.68) < 0.1
    assert u["N = 2 hypermultiplet sqrt2"]["Mt_pred"] > 173.6 and u["gauge-Higgs unification 1"]["Mt_pred"] is None


def test_kinetic_and_h45():
    k = D["kinetic_with_down"]
    assert k["P_up_only"] > 0.03 and 0 < k["P_all7"] < 0.005 and 0.05 < D["h45"]["y_over_x"] < 0.15


def test_h27():
    assert D["H27"]["P_shear_diagonal"] == 0 and D["H27"]["median_Vus_diagonal"] < 1e-12
    assert D["H27_fit"]["max_abs_log10_residual"] > 0.5
