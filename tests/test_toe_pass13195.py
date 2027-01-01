import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13194_four as F
import toe_pass13195_five as G
import toe_pass13195_couple as C
import toe_pass13195_final as T
import toe_pass13195_run as Q
import toe_pass13195_sym as S
def test_complex_squares_to_zero():
    F.P = 32003; b = T.make("T", 9); assert b.check()
    for k, d in ((2, -1), (2, 0), (3, 0), (3, 1)): X, Y = b.mat(k, d, 1)[0], b.mat(k, d + 1, 1)[0]; assert not (X @ Y % F.P).any()
def test_main_spectrum():
    F.P = 32003; b = T.make("T", 11); s = b.spec(); assert [s[k] for k in ("Q", "u", "e", "Qb", "ub", "eb")] == [3, 3, 3, 0, 0, 0] and s["trip"]["five"] == 0 and s["trip"]["bar"] == 3 and s["doub"]["five"] == 3 and s["doub"]["bar"] == 6; assert T.stable(b) == dict(V=0, Vdual=0, two=0, three=0); assert sorted(F.rank(y) for y in C.up(b)) == [0, 0, 1]
def test_proton_rule_with_control():
    F.P = 101; assert C.down(T.make("T", 12))[0]["span_udd"] == 0; b = G.W((0, 1, 2, 3, 3), (0, 4, 2, 3), (3, 3, 4), np.random.default_rng(1)); assert C.down(b)[0]["span_udd"] == 2
def test_last_pass_case_keeps_leftovers():
    F.P = 101; b = G.W((0, 1, 2, 3, 4), (0, 1, 4, 3), (0, 2, 3), np.random.default_rng(0), ((0, 0),)); s = b.spec(); assert s["Q"] == 4 and s["Qb"] == 1 and s["doub"]["five"] == 2
def test_index_per_charge():
    F.P = 101
    for k in ("T0", "B", "C"): t = T.table(T.make(k, 3)); assert np.array_equal(np.array(t["h1V"]) - np.array(t["h1Vd"])[[0, 4, 3, 2, 1]], [3] * 5) and all(a - b == 3 for a, b in zip(t["fivebar"], t["five"]))
def test_lattice():
    L = S.lattice(np.array([[2, 0], [0, 3]])); assert S.inside(L, [4, 3]) and not S.inside(L, [1, 3])
def test_top():
    assert 160 < Q.top(.69, 6.3e15, 1.8e4, 3.2e14, 2) < 166
