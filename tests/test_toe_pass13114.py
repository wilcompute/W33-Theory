import json, os, sys
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13114_magic as M, toe_pass13114_fusion as F, toe_pass13114_soup as S, toe_pass13114_records as R
D = lambda n: json.load(open(os.path.join(ROOT, "data", f"toe_pass13114_{n}.json")))


def test_magic_reproduces_published_values():
    r = M.running(1000.0)
    assert abs(M.cost(1e3, r, "t")[0] - 0.298384) < 2e-5 and abs(M.cost(1e3, r, "t", mh=1e9)[0] - 0.335687) < 2e-5
    assert abs(M.magic(np.eye(4)[None, None].repeat(40, 1).astype(complex))[0]) < 1e-12          # identity makes no magic
    rows = D("ratio")["scales"]; q = [x["SM_ratio"] for x in rows]; assert 0.66 < min(q) and max(q) < 0.73
    w = [x["sw2_cheapest_leptons"] for x in rows]; assert max(w) - min(w) < 1e-9 and rows[-1]["sw2_SM"] > 0.42


def test_reversible_law_is_a_bijection_and_irreversible_is_not():
    S.bijection_test(300)
    t = np.zeros(32, np.int64); t[0] = 7; h = np.array([0, 16]); S.run(t, h, True, 1); assert t[16] == 7      # XOR copies onto a blank
    S.run(t, h, True, 1); assert t[16] == 0                                                              # and a second pass erases the copy


def test_copying_and_charge():
    g = D("soup")["gates"]; assert g["copied_letters_with_different_charge"] == 0 and g["copiers_of_all_three"] == 2160 and g["of_those_with_charge"] == 0
    assert all(max(h[3] for h in r["history"]) <= 2 for r in D("soup")["runs"] if r["case"] == "reversible, no supply")


def test_abelian_single_higgs_never_gives_nine_connected_entries():
    r, g = F.rings(); con = lambda s: {k for k in s if F.ncomp(*F.mats(k)) == 1}
    assert not con(F.realised(*g["Z7"])) and len(con(F.realised(*r["Rep(A5)"]))) == 28
    assert F.family_count()["16 (one family)"] == 3


def test_same_state_two_arrows():
    assert abs(R.score(R.TRUE) + R.score(R.E * R.T - R.TRUE)) < 1e-9 and R.score(R.TRUE) > 0.7
