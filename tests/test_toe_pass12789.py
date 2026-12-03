"""Pass 12789."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_gfmc_validation_and_shapes():
    G = L("explore_pass12789_gfmc.json")
    v = next(r["validation"] for r in G if "validation" in r)
    assert abs(v["E0_per_plaq"] - v["ED_E0_per_plaq"]) / abs(v["ED_E0_per_plaq"]) < 0.03
    E = {r["U_over_J"]: r for r in L("explore_pass12789_extrap.json")}
    assert E[0.5]["shape_guide"][0] > 0.95 and E[0.5]["shape_extrap"][0] < 0.6         # RK flatness broken off-RK
    assert abs(E[2.0]["shape_extrap"][0] - 0.25) < 0.1                                  # confined: q^2
