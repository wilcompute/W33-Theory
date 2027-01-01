import itertools, json, os, sys
import numpy as np
D = os.path.join(os.path.dirname(__file__), "..", "data")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "analysis"))
one = lambda n: json.load(open(os.path.join(D, "toe_pass13179_" + n + ".json")))

def test_exact_law():
    r = one("law"); assert [x["N"] for x in r] == list(range(2, 13)) and all(x["bound_broken"] == 0 for x in r)
    for x in r: g = x["ground"]; assert all(g[k]["two_heights"] for k in ("3/2,9", "2,9", "3,18", "6,60")) and not g["1/2,9"]["two_heights"] and (x["N"] < 5 or not g["3/2,1"]["two_heights"])

def test_diagrams_against_matrices():                   # independent: build the law for 3 carriers as a matrix on 27^3 states
    from toe_pass13179_law import level
    N = 3; r = np.random.default_rng(0); al, ga, ka = 1., 2., 9.; sh = (3,) * 9      # axes L1 R1 F1 L2 R2 F2 L3 R3 F3
    def perm(v, p, lab): ax = list(range(9)); [ax.__setitem__(3 * i + lab, 3 * p[i] + lab) for i in range(3)]; return v.transpose(ax)
    P = list(itertools.permutations(range(3))); sg = lambda p: np.linalg.det(np.eye(3)[list(p)]); tr = [(1, 0, 2), (0, 2, 1), (2, 1, 0)]
    sym = lambda v: sum(perm(perm(perm(v, p, 0), p, 1), p, 2) for p in P) / 6
    H = lambda v: -al * sum(perm(v, p, k) for p in tr for k in (0, 1)) / 3 + ga * sum(perm(v, p, 2) for p in tr) / 3 + ka * sum(sg(p) * perm(v, p, 2) for p in P) / 6
    v = sym(r.normal(size=sh)); v /= np.linalg.norm(v)
    for _ in range(300): v = sym(12 * v - H(v)); v /= np.linalg.norm(v)
    s, a, T = level(3); E = min(-float(s[p] + s[q]) + ga * float(s[t]) + ka * float(a[t]) for p, q, t in T); assert abs((v * H(v)).sum() - E) < 1e-6

def test_pair_identity():                               # (1-SL)(1-SR) = 1-SL-SR+SF on symmetric pairs, >= 0
    r = np.random.default_rng(1); v = r.normal(size=(3,) * 6) + 1j * r.normal(size=(3,) * 6); v = v + v.transpose(3, 4, 5, 0, 1, 2); v /= np.linalg.norm(v); e = lambda *ax: np.vdot(v, v.transpose(ax)).real
    sL, sR, sF = e(3, 1, 2, 0, 4, 5), e(0, 4, 2, 3, 1, 5), e(0, 1, 5, 3, 4, 2); w = v - v.transpose(3, 1, 2, 0, 4, 5); w = w - w.transpose(0, 4, 2, 3, 1, 5); assert abs(np.linalg.norm(w) ** 2 / 4 - (1 - sL - sR + sF)) < 1e-12 and sL + sR <= 1 + sF

def test_local_cooling():
    c = one("cool"); g = [x for x in c if x["ga"] == 2 and x["ka"] == 20]; assert len(g) == 6 and all(x["left"] + x["right"] > (.999 if x["pull"] == 0 else .89) for x in g) and all(x["left"] + x["right"] < .03 for x in c if x not in g)

def test_cooling_gradient():
    from toe_pass13179_cool import V, grad
    r = np.random.default_rng(2); X, Z = (r.normal(size=(3, 3, 3)) + 1j * r.normal(size=(3, 3, 3)) for _ in range(2)); h = 1e-6; f = lambda X: float(V(X, 2., 20.)[1]); assert abs((f(X + h * Z) - f(X - h * Z)) / 2 / h / np.vdot(grad(X, 2., 20.), Z).real - 1) < 1e-5

def test_real_time():
    v = {(x["e"], x["angle"], x["t"]): complex(*x["kinetic_part_over_prediction"]) for x in one("realtime")}; assert len(v) == 16
    for e in (.2, .35):
        for a in (0, 30, 60, 75): assert abs(2 * v[e, a, .04] - v[e, a, .08] - 1) < .03

def test_vacuum():
    v = one("vacuum"); assert 130 < v["rms_over_seen"] < 145 and 90 < v["rms_over_critical"] < 100 and abs(v["rms_meV"] - 7.7) < .1 and 2.2 < v["seen_meV"] < 2.3

def test_neutrinos():
    n = one("neutrino"); a = n["heights 1:16"]; s = a["given_data"]["splitting_before_rescale"]; assert s[0] < .0501 < s[2] and abs(s[1] - .053) < .004 and a["effective_draws"] > 100 and a["p5"] > .3 and n["equal heights"]["p5"] < 1e-10 and .04 < a["measured_position"] < .05

def test_next_term():
    x = one("next"); assert len(x["slopes"]) == 5 and all(abs(q["slope"] - q["predicted"]) < 1e-3 for q in x["slopes"].values()) and x["lab"]["range_m"] < 1e-33 and x["inflation"]["short_by"] > 1e9
