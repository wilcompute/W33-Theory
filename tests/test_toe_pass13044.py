"""Pass 13044: J is the qutrit parity, flux triple fixes tau = omega, E6 bulk passes Green-Schwarz."""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13044():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13044.json")))
    assert abs(d["J"]["det"] - 1) < 1e-9 and d["J"]["inverts_D"] and d["J"]["inverts_S"] and d["tau"]["maps_27_to_27"]
    x, y = d["base_flux"]["triple_min"]; assert abs(x - 0.5) < 0.01 and abs(y - math.sqrt(3) / 2) < 0.01
    H = d["base_flux"]["hessian"]; assert abs(H[0][0] - H[1][1]) < 1e-3 and H[0][0] > 0
    assert d["gs_T"]["2"] == [] and d["gs_T"]["3"] == []
    assert any(s["n27"] == 3 and s["n78"] == 3 and s["H0"] == 7 for s in d["gs_E6"])
