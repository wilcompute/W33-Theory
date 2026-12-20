import json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
def load(n, p=13008): return json.load(open(os.path.join(ROOT, "data", f"toe_pass{p}_{n}.json")))
def test_rival_control(): c = load("rival")["control"]; assert len(c) == 101 and c[0] < 4 and c[1] > 30
def test_leptons_prefer_inverse():
    r = load("rivaljoint"); o = load("joint_fit", 13007)["3"]; assert len(r) == 48 and min(b[0] for k, b in r.items() if k.endswith("0.01")) > 70 > 11 > o[0][0] and min(b[0] for k, b in r.items() if k.endswith("0.03")) > 20 > 4 > o[1][0]
def test_charge_rule(): c = load("charge"); assert c["charge rule 2:1:3 te=0.01"][0] > 25 and 2.2 < c["free te=0.01"][4] < 2.3 and c["free te=0.01"][0] < 6
def test_neutrino_null():
    d, c = load("nu"), load("nu_control"); b = {n: min(r[0] for r in d if r[1] == n) for n in (1, 2) if any(r[1] == n for r in d)}; assert 19 < b[2] < 20 and len(c) == 8 and sum(r[1] < b[2] for r in c) >= 4
def test_potential(): p = load("potential"); assert p["one_vector_generic"][0] < 1e-8 and p["two_vectors_mild_150"][0] < 1e-9 and p["three_vectors_data"][0] > .1 and p["three_vectors_mild"][0] > .1
def test_potential_recomputed():
    from toe_pass13008_potential import analyse
    m = [1., .4, .15, 0, 0, 0]; assert analyse(1, [m + [0, 0, .8]])[0] > .1 and analyse(1, [m + [.3, -.5, .8]])[0] < 1e-6
    assert analyse(3, [load("potential")["three_vectors_mild"][3]])[0] > .1
def test_blocks_symmetric():
    import toe_pass13008_nu as N
    B = N.blocks(N.J[0][1], N.J[0][2]); assert len(B) == 16 and all(np.allclose(M, M.T) for M in B.values())
