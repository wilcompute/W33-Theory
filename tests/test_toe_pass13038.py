"""Pass 13038: parity-odd connector picks triplet A; SUSY shape rule; Cartan flux non-chiral."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13038():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13038.json")))
    assert all(s["to_A"] < 1e-10 for s in d["connector_scan"])
    o = d["odd_connector"][0]
    assert o["to_A"] > 1 and max(o["to_BC"]) < 1e-10 and o["comm_U"] < 1e-10 and o["comm_X4"] < 1e-10
    sv = d["odd_connector_singular_values"]; assert max(sv) - min(sv) < 1e-8
    assert sum(d["parity"]["plus3"]) == 1 and sum(d["parity"]["A"]) == -1
    t = d["susy_shape"]["per_multiplet"]
    assert round(t["hyper, gauge-neutral (4 scalars ; psi)"]) == 4 and round(t["gravity (g, B+ ; gravitino)"]) == -12
    assert abs(t["45 vector multiplet with Z3 B-L line"]) < 1e-9
    assert d["random_cartan_flux_has_both_signs"]
