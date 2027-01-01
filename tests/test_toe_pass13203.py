import json, os, sys

import numpy as np
import pytest

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, "analysis"))
J = lambda k: json.load(open(os.path.join(R, "data", "toe_pass13203_%s.json" % k)))


@pytest.fixture(autouse=True)
def place(monkeypatch):
    monkeypatch.chdir(os.path.join(R, "analysis"))


def test_no_second_pair_and_no_weak_bottom():
    p, w = J("pairs"), J("weak")
    assert sum(v["tried"] for v in p.values()) == 3615
    assert not [k for v in p.values() for k in v["result"] if k.startswith("pairs") and int(k.split()[1]) > 1 and k.endswith("coloured 0")]
    assert sum(v["tried"] for v in w.values()) == 12 and all(set(v["result"]) <= {"torn"} for v in w.values())


def test_quartic_blocks_of_the_best_member():
    import toe_pass13203_quartic as S

    M, I, v = S.setup(2)
    s = [(16960 >> i) & 1 for i in range(len(M))]
    assert [m for m, x in zip(M, s) if x] == [(0, 1, 0, 3, 0), (0, 2, 0, 0, 2), (1, 0, 1, 0, 2)]
    assert [np.linalg.matrix_rank((np.array(s) * v)[j]) for j in I] == [3, 2]


def test_best_member_spectrum_and_stability():
    import toe_pass13203_down as D
    import toe_pass13203_stable as H

    q, b, v = D.build(16960, 2, 9)
    assert v.ok()
    assert [len(v.ten(c)[3]) for c in range(3)] == [3, 3, 3]
    assert [len(v.five(c)[3]) for c in range(3)] == [1, 0, 0]
    assert [len(v.bars(c)) for c in range(3)] == [4, 3, 4]
    t = H.test(16960, 9)
    assert t["h0_V"] == t["h0_wedge2"] == t["h3_wedge2"] == 0


def test_best_member_couplings():
    import toe_pass13203_verify as V

    r = V.one(16960, 32003, 11)
    assert (r["up"], r["down"], r["lepton"]) == (2, 2, 3)
    assert r["udd"] is False and r["QdL"] == 1 and r["eWW"] == 0 and r["functional_rank"] == 1


def test_all_couplings_table():
    d = J("down")
    assert d["done"] == len(d["rows"]) and all(x["functional_rank"] == 1 and x["relation"] and x["tens"] == [3, 3, 3] for x in d["rows"])
    assert len([x for x in d["parity"] if (x["up"], x["down"], x["lepton"]) == (2, 2, 3)]) == 16
    assert all(x["bars"][:2] == [4, 3] and x["fives"][0] == 0 and x["fives"][2] == 1 for x in d["rows"])


def test_smooth_member_over_small_field():
    import toe_pass13203_smooth as s

    o = s.check(16960, (7,), 6)
    assert sum(x[2] == 0 for x in o) >= 3 and all(x[3] == 0 for x in o)


def test_law():
    d = J("law")
    assert d["identity_error"] < 1e-5 and abs(d["c"] - 3.044) < 0.01 and 9 < d["crossover_bits"] < 10
    for r in d["rows"][1:5]:
        assert abs(r["measured_at_best_tick"] - r["coherent"]) < 3 * r["spread"]


def test_no_free_involution():
    # one eigenspace of a reflection-like symmetry always meets the space: dimension count n + 1 = a + b
    for n, k in ((5, 2), (6, 3)):
        assert all(max(a, n + 1 - a) - 1 >= k for a in range(n + 2))
    assert max(4, 4) - 1 < 4


def test_family_is_special():
    import toe_pass13203_family as Y

    assert Y.count(3) == dict(monomials=24, rank_conditions=12, coordinate_changes=8, family_directions=9)
