import json, os, sys
import numpy as np
R = os.path.join(os.path.dirname(__file__), ".."); sys.path.insert(0, os.path.join(R, "analysis")); J = lambda n: json.load(open(os.path.join(R, "data", "toe_pass13210_%s.json" % n)))
def test_two_bodies_bind_as_in_relativity():
    import sympy as sp, toe_pass13210_bodies as B
    m, M = sp.symbols("m M", positive=True); E, K = B.still(); assert sp.simplify(E[0] - m - M) == 0 and sp.simplify(E[1] + m * M) == 0 and sp.simplify(E[2] - m * M * (m + M) / 2) == 0 and sp.simplify(K[2] - m * M * (m + M) / 4) == 0
def test_two_bodies_numerically():
    m, M, r = .01, .02, 7.; a, b = m / 2, M / 2
    for _ in range(50): a, b = m / 2 / (1 + b / r), M / 2 / (1 + a / r)
    assert abs(2 * (a + b) - (m + M - m * M / r + m * M * (m + M) / 2 / r ** 2)) < 1e-9
def test_moving_body_has_no_preferred_frame():
    import toe_pass13210_bodies as B
    A, C, T = B.drag(24); assert abs(A - 7) < 1e-4 and abs(C - 1) < 1e-4 and abs(T - 32) < 1e-3
def test_moving_body_controls_fail():
    import toe_pass13210_bodies as B
    for p in ((6, 0), (0, 1), (0, 0), (3, 1)): assert B.alpha(*B.drag(24, p)[:2]) < -2
def test_exact_solution(): assert max(J("bodies")["exact"]) < 1e-20
def test_copying_is_too_noisy():
    import toe_pass13210_noise as N
    assert N.frozen(.1) > 1
def test_exchange_is_quiet_and_keeps_the_mean():
    import toe_pass13210_swap as S
    d = J("swap"); assert d["lisa"] < 1.7e-15 / 1e3 and max(abs(x) for x in d["like"].values()) < .002 and abs(d["offset"] + d["capacity"] / 23) < .01 and S.frozen(.1) < 1e-25
def test_bits_independent_without_bodies():
    import toe_pass13210_swap as S
    like, _ = S.lattice(L=32, T=200, skip=50, ball=0, seed=3); assert all(abs(x) < .03 for x in like.values())
def test_left_over_tensor_is_the_force():
    import toe_pass13210_waves as W
    assert all(abs(c - 2) < 1e-9 and e < 1e-12 for c, e in W.rate())
    for s in (.5, 1, 3): f = W.force(.3, .2, 4, s); assert abs(f[2] - .6 * .4 / 16) < 1e-9 and abs(f[:2]).max() < 1e-12
    assert abs(W.force(.3, 0., 4, 1)).max() < 1e-12
def test_ripple_speed():
    import toe_pass13210_waves as W
    k, g = W.ripple(); assert k == "Derivative(h(t, z), t)**2/2" and g == "-Derivative(h(t, z), z)**2/2"
def test_random_walks_are_too_slow_and_waves_are_not():
    import toe_pass13210_reach as H
    D = 52e-6 * H.c / 3; assert H.reach(H.l * H.c / 6, H.AGE) < 1e-4 and H.wait(D, 1.496e11) > 5 * H.AGE and H.wait(D, 3.84e8) > 1e5 * H.YR
    f = H.wave(); assert abs(f[:300] - 1).max() == 0 and abs(f[302:]).max() == 0
def test_straight_then_random_carriers_fall_too_fast_nearby():
    d = json.load(open(os.path.join(R, "data", "toe_pass13210_reach.json")))["walk"]; m, w = np.array(d[1]), np.array(d[2]); assert abs(m[0] - 1) < .25 and abs(m[3:5] / w[3:5] - 1).max() < .05
