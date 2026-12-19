"""Pass 12987: one-vector determinant theorem, null zero modes, point masses."""
import json, os
import numpy as np
r = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "toe_pass12987_sphere.json"), encoding="utf-8"))

def test_one_light_vector():
    assert r["one_vector_max_im_det"] < 1e-8 and r["two_vectors_im_det_control"] > .05

def test_decoupling():
    f = r["loop_function"]["light_a"]; assert abs(f[-1] / f[-2] - 1) < 1e-3 and r["loop_function"]["heavy_b"][-1] < 2e-3 * r["loop_function"]["heavy_b"][0] * 2

def test_null_modes_and_point_masses():
    v = lambda z: np.array([1, 2 ** .5 * z, z * z]) / (1 + abs(z) ** 2); e = np.array([[0, 0, 1], [0, -1, 0], [1, 0, 0]]); assert all(abs(v(z) @ e @ v(z)) < 1e-14 for z in (0, 1j, .3 - 2j)); assert r["null_vector_max"] < 1e-13 and r["propagation_preserves_rank_one"] < 1e-12

def test_fits():
    p = {k: x["relative_to_null"] for k, x in r["points"].items()}; assert .05 < p["three points on a mirror circle"] < .2 and .02 < p["same + adjoint term for CP"] < .08
