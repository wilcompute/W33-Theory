"""Pass 12995: real sizes, joint fit, 8D model on CP2."""
import json, os, sys
import numpy as np, sympy as sp
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
D = lambda n: json.load(open(os.path.join(ROOT, "data", f"toe_pass12995_{n}.json")))
def test_preset_rule():
    assert D("real")["branch_12"][0][0] < 6
def test_joint_fit_rebuilds():
    import toe_pass12995_nufit7 as N
    d = D("nufit7")["12"]; j = D("joint")["12"]; a = ((np.sign(j["up"]), np.sign(j["down"])), np.sign(j["lepton"]), np.sign(np.array(j["neutrino"])[1:] / j["neutrino"][0]), j["turn"])
    r = N.Jn.res(np.array(d["x"]), *a, T=N.T7); assert abs(np.sum(r ** 2) - d["chi2"]) < 1e-3 and d["chi2"] < 6.5; p = N.predict(np.array(d["x"]), a); assert 13 < p[0] < 16 and 59 < p[1] < 60 and 2.6 < p[3] < 3
    W = N.Jn.parts(np.array(d["x"]), *a)[1]; G = W.conj().T @ W; assert abs((G[0, 1] * G[1, 2] * G[2, 0]).real - abs(G[0, 1] * G[1, 2]) ** 2) < 1e-10  # right angle at point 2
def test_sphere_control_of_stability_derivation():
    """same linearised equations with internal dimension 2 (k = 1): m^2 = L + 1/2 +- sqrt(12 L + 1)/2"""
    L, x = sp.symbols("L x"); c = sp.Matrix([[-sp.Rational(1, 2), -(1 - L / 2) / 2]]); M = sp.diag(L + 1, L - 2) + sp.Matrix([-2 * L, -4]) * c; assert sp.expand(M.charpoly(x).as_expr() - ((x - L - sp.Rational(1, 2)) ** 2 - (12 * L + 1) / 4)) == 0
def test_cp2_spectrum_polynomial_and_no_tachyon():
    L, x = sp.symbols("L x"); c = sp.Matrix([[-sp.Rational(3, 8), L / 8, -(1 - L / 2) / 2]]); M = sp.diag(L + sp.Rational(2, 3), L + 2, L - 2) + sp.Matrix([-4 * L / 3, 4, -4]) * c
    assert sp.expand(3 * M.charpoly(x).as_expr() - (3 * x ** 3 - (9 * L + 8) * x ** 2 + (9 * L ** 2 + 6 * L + 4) * x - L * (L - 2) * (3 * L + 4))) == 0; e = D("eight"); assert e["min_m2"] > .6 and e["anomaly_remainder"] == "0" and e["index"]["-2.5"] == 3
def test_control():
    c = D("control"); assert c["joint_control"]["n"] >= 40 and min(c["two_qutrit_orbit_misfit"].values()) > .02 and np.argmin(c["mirror_2"]) == 3
