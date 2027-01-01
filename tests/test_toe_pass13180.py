"""Pass 13180: origin of the costs, left and right as one vacuum, neutrino check, counting errors, forces as checks."""
import json, pathlib, sys
from fractions import Fraction as Fr
import numpy as np
import pytest
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13180_code as code
import toe_pass13180_law as law
import toe_pass13180_walls as walls
J = lambda n: json.loads((R / "data" / f"toe_pass13180_{n}.json").read_text())
def test_pair_cost_is_the_cubic():
    K = np.einsum("ija,kla->ijkl", law.d[:9, :9], law.d[:9, :9]).reshape(81, 81); P = np.eye(81).reshape(3, 3, 3, 3, 81); a = P.transpose(2, 1, 0, 3, 4).reshape(81, 81); b = P.transpose(0, 3, 2, 1, 4).reshape(81, 81); assert abs(K - (np.eye(81) - a) @ (np.eye(81) - b)).max() < 1e-12
def test_forces_left():
    o = J("law"); assert o["E6_dim"] == 78 and o["tri_dim"] == 24 and o["forces_left"]["left"]["E6"] == [78, 45, 24, 11] and o["forces_left"]["left"]["SU3cubed"] == o["forces_left"]["right"]["SU3cubed"] == [24, 15, 12, 11] and o["massless_matter"]["left"] == [81, 48, 45, 38]
@pytest.mark.parametrize("x,k", [(Fr(3, 5), 3), (Fr(7, 10), 2), (Fr(19, 10), 2), (Fr(21, 10), 1)])
def test_ladder_window(x, k): assert sum(n > 0 for n in law.scan(200, x)) == k
def test_ladder_ratio(): a, b, _ = law.scan(600, Fr(1)); assert abs(a / b - 3) < .05
def test_left_and_right_are_connected():
    p = walls.path(); assert p["rise_on_coloured_path"] < 1e-12 and p["rise_on_direct_path"] > .03 and p["coloured_choices"] == 6
def test_gradient():
    r = np.random.default_rng(5); c = lambda: r.normal(size=(27, 3)) + 1j * r.normal(size=(27, 3)); x, v = c(), c(); f = lambda y: sum(walls.parts(y, .5, 1, 1, .3)); assert abs((f(x + 1e-5 * v) - f(x - 1e-5 * v)) / 2e-5 / (walls.grad(x, .5, 1, 1, .3).conj() * v).sum().real - 1) < 1e-6
def test_forces_see_half():
    n, X, h, m, _ = code.build((3, 3, 3)); z = np.zeros((1, n), int); assert code.sgn(X, h) == 0 and code.rank3(X) + code.rank3(h) == n
    assert code.single(X, z, n)["unseen"] == 216; s = code.single(X, h, n); assert s["unseen"] == 0 and s["distinct_signals"] == 8 * n
def test_slab_holds_one_trit():
    for s in J("code")["slab"]: assert s["stored_trits"] == 1 and s["line_new"] and s["sheet_new"] and s["clash"] == 0 and s["unseen"] == 2 * (s["w"] - 1) * s["L"] ** 2
def test_counting_errors_excluded():
    o = J("vacuum"); assert o["nearly_random"]["microwave sky"] > 1 and o["random"]["today"] > 50 and o["bunching_needed_a_below"] < -.6 and o["amplitude_then"] < 1e-20
def test_neutrino_prefers_small_step():
    o = J("neutrino"); k = list(o); assert all(o[a]["chi2"] < o[b]["chi2"] for a, b in zip(k, k[1:])) and o["0.667"]["splitting_given_mixing"][0] < .0501 < o["0.667"]["splitting_given_mixing"][2] and o["1.500"]["splitting_given_mixing"][0] > .0501
def test_wall_dissolves_only_with_free_colour():
    w = J("wall1d"); end = {}
    for z in w: end.setdefault((z["m2"], z["colour"]), []).append(z["run"][-1][1])
    assert max(end[0., 1]) < 1e-3 and min(end[0., 0]) > .21 and min(end[.3, 1]) > .21 and end[.1, 1][0] > end[.03, 1][0] > end[.01, 1][0]
def test_cooling_reaches_lowest_state():
    assert all(abs(z["law_energy"] - .875) < 1e-9 and z["pair_cost"] < 1e-12 for z in J("walls")["cool"])
