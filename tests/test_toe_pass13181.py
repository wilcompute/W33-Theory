"""Pass 13181: E6 force makes families repel, walls with forces, heat bath as repair, energies built from squares."""
import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13181_force as F
J = lambda n: json.loads((R / "data" / f"toe_pass13181_{n}.json").read_text())
def test_exchange_identity():
    W, H = F.W_matrix(); S = np.eye(729).reshape(27, 27, 729).transpose(1, 0, 2).reshape(729, 729); assert len(H) == 78 and abs(12 * W - 2 * np.eye(729) - 6 * S + 6 * F.D2.T @ F.D2).max() < 1e-12
    r = np.random.default_rng(4); X = r.normal(size=(27, 3)) + 1j * r.normal(size=(27, 3)); m = np.einsum("if,aij,jf->a", X.conj(), H, X).real; assert abs((m ** 2).sum() / F.energy(X, 0.) - 1) < 1e-12
def test_gradient():
    r = np.random.default_rng(5); c = lambda: r.normal(size=(27, 3)) + 1j * r.normal(size=(27, 3)); x, v, m = c(), c(), np.array([-1, -.5, 0]); assert abs((F.energy(x + 1e-5 * v, 1., m) - F.energy(x - 1e-5 * v, 1., m)) / 2e-5 / (F.grad(x, 1., m).conj() * v).sum().real - 1) < 1e-6
def test_threshold_is_one_half():
    q = J("force")["ratio"]; assert q["0.45"]["merge"] > .5 and q["0.55"]["merge"] < 1e-10 and abs(q["2.0"]["energy"] - 1 / 3) < 1e-9
def test_free_amplitude_window():
    q = J("force")["free_amplitude"]; n = {k: sum(z > 1e-4 for z in v["occupied"]) for k, v in q.items()}; assert n == {"0.2": 3, "0.3": 3, "0.37": 2, "0.5": 2, "0.7": 2, "0.8": 1}
    for k in ("0.37", "0.5", "0.7"): d = float(k); a, b, _ = q[k]["occupied"]; assert abs(2 * (a - b) - 10 * d / (3 * (2 - d))) < 1e-4
def test_yukawa_masses_give_one_height(): assert J("force")["yukawa_masses"]["forces_left"] == 45
def test_walls():
    o = J("wallforce"); w = lambda l, M: [z["wall"] for z in o["walls"] if z["links"] == l and z["M2"] == M]; assert o["swap_element_misfit"] < 1e-9 and max(w("E6", 0.)) < 1e-5 and min(w("E6", .01)) > .07 and max(w("E6", .01)) < .09 and all(abs(z - .1064) < 1e-4 for z in w("none", 0.) + w("SU3^3", 0.) + w("E6", 1.))
def test_bath_keeps_value_not_phase():
    r = J("repair"); k = {(z["kind"], z["T"], z["L"]): z for z in r}; assert all(k["value", .5, L]["kept"] == 1 and k["value", .66, L]["kept"] == 0 for L in (4, 6, 8)); assert all(z["kept"] == 0 and z["median"] < 100 for z in r if z["kind"] == "phase")
def test_squares():
    o = J("squares"); assert max(o["with mirror"].values()) < 1e-12 and np.allclose(list(o["alone"].values()), [1 / 3, 5 / 24, 1 / 6]) and o["choice energy / seen, from partner masses 13 TeV"] > 1e80 and o["neutral"]["0.7"]["0.667"][0] < .0501 < o["neutral"]["0.7"]["0.667"][2]
