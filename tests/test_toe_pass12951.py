"""Pass 12951 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12951_round.json")))


def test_tanbeta_map_unique_corner():
    m = D["tanbeta_map"]
    assert abs(m["1.0"]["c"] - 1.265) < 0.02 and m["2.0"]["c"] < 1.0 and m["50.0"]["c"] < 1.0
    assert all(0.6 < v["btau"] < 0.85 for v in m.values() if v)


def test_kinetic_rescue():
    k = D["kinetic_rescue"]
    assert k["fraction"] > 0.02 and k["symmetric_D_hits"] == 0


def test_gut_threshold_and_su33():
    assert 0.15 < D["gut_threshold"]["total"] < 0.4 and D["su33"]["Mt_shift_est"] > 0.5
