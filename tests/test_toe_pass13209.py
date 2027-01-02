import glob, json, os, sys
import numpy as np
R = os.path.join(os.path.dirname(__file__), ".."); sys.path.insert(0, os.path.join(R, "analysis")); J = lambda n: json.load(open(os.path.join(R, "data", "toe_pass13209_%s.json" % n)))
def test_layers_typical_and_anarchy_excluded():
    import toe_pass13209_layers as L
    a, b = L.score(L.worlds(20000, 6, 1, 77)), L.score(L.worlds(20000, 0, 0, 78)); assert a["chi2"] < 14 and a["p"] > .4 and b["chi2"] > 300
def test_layers_swapped_fail():
    d = J("rival"); assert d["swapped"]["chi2"] > 50 and d["evidence"][0] > d["evidence"][1] and d["charges"][0]["logdens"] > -20
def test_worlds_give_proper_mixings():
    import toe_pass13209_layers as L
    w = L.worlds(500, 3, 1, 1); assert w.shape == (500, 14) and (w > 0).all() and (w[:, [6, 7, 8, 10, 11, 12]] <= 1).all() and (w[:, 0] <= w[:, 1]).all()
def test_age_does_not_depend_on_step():
    m = [json.load(open(f))["mean"] for f in glob.glob(os.path.join(R, "data", "toe_pass13209_age_*.json"))]; assert len(m) == 3 and max(x[0] for x in m) < 2 * min(x[0] for x in m) and all(x[0] > 2 * x[1] for x in m)
def test_points_in_plane_and_distinct():
    import toe_pass13209_points as P, toe_pass13206_complex as C
    M = C.member(np.zeros(7), np.random.default_rng(1).normal(size=800)); r = np.random.default_rng(2); B = r.normal(size=(8, 3, 6)) + 1j * r.normal(size=(8, 3, 6)); z, o = P.plane(M.p, B, r); q = np.linalg.qr(B.transpose(0, 2, 1))[0]; assert o.max() < 1 - 1e-9
    for a, Q in zip(z, q): assert abs(a - (a @ Q.conj()) @ Q.T).max() < 1e-9
    assert max(abs(P.ev(f, z)).max() for f in M.p) < 1e-9
def test_curvature_converged():
    for s in (1, 2):
        a, b = J("mixing_%d_40_0.02" % s), J("mixing_%d_40_0.01" % s)
        for k in ("t1", "t2", "b1"): x, y = np.array(a["R"][k]), np.array(b["R"][k]); assert np.linalg.norm(x - y) < .12 * np.linalg.norm(y)
def test_kernel_universal_when_masses_equal():
    import toe_pass13209_predict as P
    Y = np.diag([1., .1, 0]); F = P.kernel(Y, np.eye(3), np.eye(3), 1.); assert np.allclose(F, Y * .5, atol=1e-3)
def test_kernel_lifts_rank():
    import toe_pass13209_predict as P
    r = np.random.default_rng(0); h = lambda: (lambda a: np.eye(3) + .2 * (a + a.T))(r.normal(size=(3, 3)) / 3); assert np.linalg.matrix_rank(P.kernel(np.diag([1., .1, 0]), h(), h()), tol=1e-9) == 3
def test_prediction_table():
    d = J("predict"); assert len(d) == 10 and sum(x["worst"] < 2.6 for x in d) == 8 and all(.2 < x["ratio"] < 1 for x in d) and all(x["kaon"] > 1 for x in d)
def test_gap():
    d = J("gap"); assert max(abs(x["percent"]) for x in d) < 1.6 and len({(x["seed"], x["n"]) for x in d if x["kaon_re"] < 1}) == 4
def test_numbers_stable_from_degree_two_to_three():
    a, b = J("hym_0_2_2")["rows"], J("hym_0_2_3")["rows"]
    for x, y in zip(a, b): assert all(abs(np.log(x["row"][k] / y["row"][k])) < .25 for k in ("ct", "sb", "mutau", "etau", "Vcb", "Vub", "Vus", "btau"))
