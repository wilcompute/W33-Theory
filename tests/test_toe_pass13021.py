import json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass13021_flux.json")))
def test_flat_higgs_is_universal():
    import toe_pass13021_flux as F
    P, X, Y = F.modes(60); assert np.abs(F.overlap(P, np.ones_like(X)) - np.eye(3)).max() < 1e-12 and D["ripple"][1] > .01
def test_weyl_gaussian(): assert all(abs(r[2] - r[4]) < 1e-9 and r[3] < 1e-12 for r in D["weyl"])
def test_rank_two(): a = np.random.default_rng(0).normal(size=3); assert np.linalg.matrix_rank(np.array([[0, a[2], -a[1]], [-a[2], 0, a[0]], [a[1], -a[0], 0]])) == 2
def test_points_and_theta(): assert D["points"]["M_D"]["4"] < 1e-8 < D["points"]["M_D"]["3"] and D["hesse_spread"] < 1e-12 and D["theta"][0][2] > 1.2e-10
