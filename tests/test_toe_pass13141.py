"""Pass 13141: quick checks."""

import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def data(n):
    return json.load(open(ROOT / f"data/toe_pass13141_{n}.json"))


def test_zoo_and_bound():
    q = data("symmetry")
    c = [x for x in q if x["kind"] == "closed"]
    assert sorted(x["n"] for x in c) == [120, 125, 148, 168, 194, 226, 268, 406, 5880, 6600, 12360]
    for x in c:
        assert x["sphere"] and x["euler"] == 0 and x["symmetry"] == x["candidates"]
        assert x["families"] <= x["symmetry"] * x["kinds"] and x["kinds"] <= x["rules"] and x["symmetry"] <= 14400
    e = {x["rules"]: x["exponents"][-1] for x in q if x["kind"] == "open"}
    assert all(2.9 < e[r] < 3.15 for r in (12, 17, 28, 37)) and e[20] > 6 and e[23] > 6


def test_one_rule_universe():
    from toe_pass13141_symmetry import regrow
    from toe_pass13140_closed import sphere

    line = next(x for x in open(ROOT / "data/toe_pass13141_universes.txt") if x.startswith("closed 120 ") and "rules 1 " in x)
    L, link, cnt, T, F = regrow(line, 10**6)
    assert (len(L), len(cnt), len(T), len(F)) == (120, 720, 600, 0) and sphere(T)


def test_notes():
    q = data("notes")
    for s, m in (("5880", 49), ("6600", 55)):
        assert all(g["spread"] < 1e-6 for g in q[s]["groups"][:6]) and q[s]["groups"][6]["spread"] > 0.1
        assert q[s]["glued"] == m and q[s]["orbit"] == [120] and q[s]["own_partner"] == 0
        e = np.array(q[s]["glued_notes"])
        assert abs(e[0]) < 1e-6 and e[1] > 90
    assert [m for _, m in q["cell600"]["light"][1:5]] == [6, 16, 30, 48]


def test_copies_and_light():
    q = data("copies")
    assert all(sorted(m for _, m in x["forms"]) == [1, 1, 3, 3] for x in q["rest"])
    e = np.sort(np.abs(next(x for x in q["light"] if x["M"] == 1.0)["speed_levels"]))
    assert (e[:2] < 0.06).all() and np.allclose(e[2:6], 1, atol=1e-3)


def test_shares():
    from toe_pass13141_shares import spread

    q = {x["group"]: x for x in data("shares")}
    assert all(x["arrow"] < 1e-9 for x in q.values()) and q["3"]["no_arrow"] > 0.1 and q["2x2"]["no_arrow"] < 1e-9
    c, w = np.array([0.8, 1.0, 1.3]), np.exp(2j * np.pi / 3)
    S = np.roll(np.eye(3), 1, 0)
    assert spread(c, 1j * S - 1j * S.T) < 1e-9 < 0.1 < spread(c, S + S.T) and abs(w) > 0


def test_jumps():
    q = data("jumps")
    assert sum(x["far"] > 1 for x in q if x["kind"] == "gap") == 3
    assert sum(x["least"] == 4 for x in q if x["kind"] == "extra") == 4
    assert all(x["cancelled"] is None for x in q if x["kind"] == "both")
