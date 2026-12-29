"""Pass 13124: slowed carriers, other tests of gravity, random mass events, self-carried news, one pass per meeting, reversible thrift."""

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def load(name):
    return json.loads((ROOT / "data" / f"toe_pass13124_{name}.json").read_text())


def test_traffic_rule_from_slowed_carriers():
    d = load("bend")
    for s in (0.7, 0.5):
        q = [r for r in d if r["d"] == 3 and r["slow"] == s and not r["refract"]]
        assert abs(np.mean([r["density"] for r in q]) * s - 1) < 0.02
        assert abs(np.mean([r["meetings"] for r in q]) * s - 1) < 0.03
    q = [r["density"] for r in d if r["d"] == 3 and r["slow"] == 0.5 and r["refract"]]
    assert abs(np.mean(q) - 8) < 0.2


def test_post_newtonian_numbers():
    import sympy as sp

    d, s = sp.symbols("d s", positive=True)
    e = sp.symbols("e")
    a, n = -(s + 1) / (d + 1), (d - s) / (d + 1)  # A = c**a, N = c**n
    assert sp.simplify(n - a - 1) == 0 and sp.simplify(n + d * a + s) == 0
    assert sp.simplify((-a / n).subs(s, 1) - 2 / (d - 1)) == 0
    assert (-a / n).subs({s: 5, d: 3}) == -3
    p = load("tests")["ppn"]
    assert (p["alpha1"], p["alpha2"], p["gamma"]) == (-8, -1, "1")
    k = sp.Symbol("k", positive=True)
    c2 = sp.series((1 - 2 * e / k) ** k, e, 0, 3).removeO().coeff(e, 2) / 2
    assert sp.simplify(c2 - (1 - 1 / k)) == 0


def test_random_events_cost_coherence():
    t = load("tests")
    for key in {(r["mass"], r["p"]) for r in t["noise"]}:
        q = [r for r in t["noise"] if (r["mass"], r["p"]) == key]
        assert abs(np.mean([r["rate"] for r in q]) / q[0]["predicted"] - 1) < 0.02
    assert t["limits"]["caesium atom, held 60 s"]["over_planck"] < 1e-10


def test_news_carried_by_light():
    d = [r for r in load("news") if r["meetings"] == 100000]
    m = {v: np.array([r["chain"] for r in d if r["v"] == v]) for v in (0.0, 0.6, 0.8)}
    assert max(x.mean() for x in m.values()) / min(x.mean() for x in m.values()) < 1.1
    assert all(r["jump_per_length"] < 0.05 for r in d)


def test_only_smallest_copier_without_a_loop():
    from toe_pass13124_once import clean

    assert clean([7] + [0] * 15) == 1 and clean([0] * 16) == 0
    assert clean([7, 2, 4] + [0] * 12 + [13]) == 16
    d = [r for r in load("once") if r["kind"] == "life" and r["triples"]]
    assert all(r["founder_string"] < 0.001 for r in d)
    assert all(r["families"] < 0.001 for r in d if r["start_mark"])


def test_reversible_thrift():
    from toe_pass13124_thrift import back, forth, world

    S, H, P, ptr, z = world("contest", 20, 5, m=8)
    a, b = S.copy(), z.copy()
    forth(S, H, P, ptr, z, 8, 0, 80, 0.2, 5e-3)
    assert not (S == a).all()
    back(S, H, P, ptr, z, 8, 0, 80, 0.2, 5e-3)
    assert (S == a).all() and (z == b).all() and not P.any() and not ptr.any()
    q = [r for r in load("thrift") if r["mode"] == "contest"]
    assert len(q) == 16 and sum(r["tidy_share_last"] > 0.5 for r in q) == 15
