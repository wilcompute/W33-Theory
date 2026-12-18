"""Pass 12985: universal coupling from SO(3), vanishing radiative theta, fits, controls."""
import json, os
import numpy as np
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data"); J = lambda n: json.load(open(os.path.join(D, f"toe_pass12985_{n}.json"), encoding="utf-8"))

def test_invariants_vanish_for_universal_coupling():
    r = np.random.default_rng(0); q = lambda: np.linalg.qr(r.normal(size=(3, 3)) + 1j * r.normal(size=(3, 3)))[0]
    def inv(xu, xd):
        A = lambda x, a: np.outer(x[:, a], x[:, a].conj()); B = lambda x, a: np.outer(x[:, a], np.linalg.inv(x)[a]); return max(abs(np.trace(A(xu, a) @ A(xu, b) @ B(xd, c)).imag) + abs(np.trace(A(xu, a) @ B(xd, c)).imag) for a in range(3) for b in range(3) for c in range(3))
    assert inv(.9 * q(), .3 * q()) < 1e-14 and inv(q() * [1, .5, .2], q() * [1, 1, .5]) < 1 and inv(r.normal(size=(3, 3)) + 1j * r.normal(size=(3, 3)), q() @ np.diag([1, .3, .1]) @ q()) > 1e-3

def test_theta_control_and_models():
    t = J("theta"); c = t["control"]; assert c["(10,3)"]["kept"] > .99 and abs(c["(100,10)"]["kept"] - .2) < .04 and all(-6.5 < c[k]["log10_theta_uud"][1] < -5 for k in c)
    m = t["models"]; assert t["universal_coupling_max_theta"] < 1e-18 and m["Pass 12984, charges (1,0,-1)"]["allowed"] < .3 and m["SO(3) universal coupling, correction kappa = 0.1"]["allowed"] > .99

def test_fits():
    r = J("so3_breaking"); assert .2 < r["S"]["relative_to_null"] < .4 and r["D"]["P"] == 0 and r["P"]["relative_to_null"] > .1; u = J("tests"); assert u["U"]["relative_to_null"] > .12 and u["P2"]["relative_to_null"] > .3

def test_two_vectors_give_no_third_family_mixing():
    r = np.random.default_rng(1); f = r.normal(size=(3, 2)) + 1j * r.normal(size=(3, 2)); M = lambda c: np.eye(3) * c[0] + f @ np.diag(c[1:]) @ f.conj().T
    a, b = (np.linalg.eigh(M(c))[1] for c in ((1, 40., 3.), (2, 9., 70.))); V = np.abs(a.conj().T @ b); assert np.allclose(V[0], [1, 0, 0], atol=1e-9)

def test_unification():
    u = J("tests")["unification"]; assert abs(u["shift_Mt_GeV"]) < .1 and 20 < u["partners"]["inv_alpha"] < 30 and 1e16 < u["no_partners"]["M_G"] < 8e16
