"""Pass 12980: explicit K3 and bundle, Z3 x Z3 level matching, falsifier table."""
import json, os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
J = lambda n: json.load(open(os.path.join(D, f"toe_pass12980_{n}.json"), encoding="utf-8"))

def test_k12_and_pure_phase():
    k = J("k3"); assert k["gram"] == {"rank": 20, "positive": 1}; t = k["tau"]["j-shift 1"]
    assert (t["rank"], t["norm4"], t["norm6"], t["norm10"]) == (12, 756, 4032, 60480)
    c = t["sigma_characters_h1"]["10"]; assert c["(3, 0, 0)"] == 6048 and sum(c.values()) == 60480

def test_level_matching_needs_the_whole_group():
    t = J("k3")["tau"]; assert t["j-shift 1"]["consistent_pairs"] == 535248 and t["j-shift 0"]["consistent_pairs"] == 0
    # Q = m^2 + n^2 on Z3 x Z3 satisfies the parallelogram law; the naive choice Q(sigma) = 0 does not
    law = lambda qs, qt, a, b: (a + b - 2 * qs - 2 * qt) % 3 == 0
    assert law(1, 1, 2, 2) and not law(0, 1, 2, 2)

def test_example_pair_norms():
    """rebuild the intersection form independently and check L^2 = -10, L'^2 = -6 for the published example from its 24 degrees"""
    import numpy as np, itertools
    n = [("F", i) for i in range(3)] + [("G", j) for j in range(3)] + [(c, i, j) for i, j in itertools.product(range(3), repeat=2) for c in "AB"]; ix = {x: k for k, x in enumerate(n)}; M = -2. * np.eye(24)
    for i, j in itertools.product(range(3), repeat=2):
        for a, b in ((("F", i), ("A", i, j)), (("A", i, j), ("B", i, j)), (("B", i, j), ("G", j))): M[ix[a], ix[b]] = M[ix[b], ix[a]] = 1
    for d, want in zip(J("k3")["tau"]["j-shift 1"]["example_pair"], (-10, -6)):
        v = np.zeros(24); [v.__setitem__(ix[eval(k)], x) for k, x in d.items()]; assert abs(v @ np.linalg.pinv(M) @ v - want) < 1e-8
        T = [ix[(x[0], (x[1] + 1) % 3) if len(x) == 2 else (x[0], (x[1] + 1) % 3, (x[2] + 1) % 3)] for x in n]; assert not (v + v[T] + v[T][T]).any()

def test_falsifiers():
    f = {r["field"]: r for r in J("rest")["falsifiers"]}; assert f["complete 5 + 5bar"]["J"] == "0" and f["singlet vectorlike top (T)"]["verdict"].startswith("excludes") and f["wino triplet"]["J"] == "-12"
