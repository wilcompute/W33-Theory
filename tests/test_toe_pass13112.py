import json, os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import numpy as np
import toe_pass13112_ecology as E, toe_pass13112_higgs as H


def test_light_higgs_needs_order_three():
    g, t = H.spectrum(None), H.spectrum(3); assert g["l'"] == t["l'"] == t["l'^c"] == (1, 1) and g["l'^c"] == (0, 0)
    for s in (g, t): assert all(s[x] == (3, 0) for x in ("q", "q^c", "l", "l^c", "N")) and all(s[x] == (0, 0) for x in ("q'", "q'^c", "U", "(3,2,2)")) and all(s[x] == (0, 3) for x in ("D", "D^c", "Delta"))
    assert H.spectrum(2)["l'^c"] == (0, 0)


def test_surface_and_operator_class():
    s = H.surface(); P = s["prime"]; u, v, h = s["P"]; a2, b3 = s["fibre"]; assert (h * h - v**3 - a2 * v - b3) % P == 0 and (3 * v**4 + 6 * a2 * v * v + 12 * b3 * v - a2 * a2) % P == 0      # 3-division polynomial
    n, al = np.array([1, 0]), np.array([0, 1]); assert (n + (n - al) - (n - 2 * al) - 3 * al - (n - 2 * al) == 0).all()          # q q^c Hbar_L Hbar_R Nbar


def test_positions_bound():
    r = np.random.default_rng(5); S = H.steps(1.3j + .2, 40000, r); m = S[abs(S[:, 1] - 6.27) < .3]; assert len(m) > 100 and m[:, 0].max() < .02


def test_weyl_sum_frame_independent():
    sv = lambda T: np.linalg.svd(T.transpose(0, 2, 1, 3).reshape(9, 9), compute_uv=False); a = sv(H.tensor(.1 + 1.2j, (.3, .2))); assert np.allclose(a, sv(H.tensor(.1 + 1.2j, (1.3, .2)))) and np.allclose(a, sv(H.tensor(.1 + 1.2j, (.3, -.8))))


def test_core_exponent():
    a, b = H.core(1e-1)[0], H.core(1e-4)[0]; assert abs(np.log(a / b) / np.log(1e3) - 2 / 3) < 1e-6


def test_ecology():
    assert all(3 * c > a for _, c, a in E.casimirs()); x = E.flow([1.2, 1e-2, 1e-4], 3, 6, 40.); assert np.allclose(x, 16 / 21)
    y = E.flow([1.2, 1e-2, 1e-4], -3, 12, 2.); assert y[0] > 1 and max(y[1:]) < 1e-5
