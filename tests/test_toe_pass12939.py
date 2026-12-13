"""Pass 12939 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12939_round.json")))


def test_sequestered_moduli_harmless_unsequestered_not():
    for k, v in D["moduli_under_isocurvature"].items():
        if "unsequestered" in k:
            assert v["dNeff"] > 1
        else:
            assert v["dNeff"] < 1e-4 and v["H_I_max"] < 1e7


def test_calibration():
    c = D["calibration"]
    assert 0.25 < c["173.34, 0.1184"]["diff"] < 0.45 and c["172.52, 0.118"]["diff"] > 0.5 and c["slope_at_172p71"] < -1.3


def test_bprime_radion_and_ad():
    assert D["Bprime_radion_m0.005"]["phi_over_MP"] < 1e-6 and D["affleck_dine_mnu1"]["1e+09"] < 1e-5
