"""Pass 12984: exact parity + intact multiplets => family group in O(3); tomotope group; EDM control; leptons."""
import json, os
import numpy as np
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data"); J = lambda n: json.load(open(os.path.join(D, f"toe_pass12984_{n}.json"), encoding="utf-8"))

def test_symmetric_unitary_means_real():
    rng = np.random.default_rng(0)
    for _ in range(20):
        V = np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))[0]; U = V @ V.T; assert np.allclose(U @ U.conj(), np.eye(3))      # P^2 = 1
        O = np.linalg.qr(rng.normal(size=(3, 3)))[0]; g = V @ O @ V.conj().T; assert np.allclose(g @ U @ g.T, U)
        h = np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))[0]; assert not np.allclose(h @ U @ h.T, U)

def test_unique_charges():
    r = J("family_o3"); assert r["commuting_algebra_dimension"] == 3 and r["charge_patterns_intact_multiplets"] == [[-k, 0, k] for k in (4, 3, 2, 1)]

def test_quarks():
    q = J("family_o3")["quarks"]; assert .1 < q["relative_to_no_parity"] < .25 and max(q["runs"]) / min(q["runs"]) < 1.5

def test_tomotope_group():
    t = J("family_o3")["tomotope"]; assert (t["order"], t["classes"], t["normal_four_groups"], t["triplets"], t["sextets"]) == (96, 10, 3, 6, 1) and t["shared"] == 6 and 1 + 1 + 4 + 54 + 36 == 96
    c = J("family_o3")["mixing_columns"]; assert c["shared triangle group S3"] == [[0, .5, .5]] and [.1667, .1667, .6667] in c["tetrahedral facet"]

def test_edm_control():
    for k, v in J("edm_tests")["control"].items(): assert abs(v["ours_relative_to_kept"] - v["published"]) < .03

def test_leptons():
    l = J("leptons"); assert .4 < l["allowed_over_none"] < 1.1 and 4 < l["best_free_over_allowed"] < 12
