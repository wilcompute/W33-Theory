"""Pass 13120: evolution inside one static state; reserve; quiet beginnings; thrift; separate parts."""

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def load(name):
    return json.loads((ROOT / "data" / f"toe_pass13120_{name}.json").read_text())


def test_static_state_equals_random_soup():
    from toe_pass13120_dice import tiny

    t = tiny(3)
    assert t["norm"] < 1e-12 and t["difference"] < 1e-12
    assert t["state"][-1][0] + t["state"][-1][1] > 1


def test_lead_needs_reserve():
    for r in load("dice")["competition"]:
        if r["advantage"] and r["reserve"] >= 3:
            assert r["best_share"] > 0.64 and r["final_share"] < 0.52
        else:
            assert r["best_share"] < 0.54


def test_quiet():
    d = load("quiet")
    assert all(3.85 < e < 4.1 for b in d["strengths"] for e in b["exponents"])
    assert sum(a["other_quietest"] < min(a["uniform"]) for a in d["all_quiet"]) == 24
    m = [np.mean([c["uniform_slowest_over_typical"] for c in d["direction"] if c["difference"] == x]) for x in (0.01, 0.1)]
    assert 50 < m[1] / m[0] < 200


def test_isolation_removes_reward_for_greed():
    R = [r for r in load("thrift") if r["mutation"] == 1e-4]
    app = lambda k, v: np.median([r["at_pages_left"]["25"][2] for r in R if r["kind"] == k and r["move"] == v])
    a = [app("common", 0.0)] + [app("families", v) for v in (1e-2, 1e-3, 3e-4, 1e-4)]
    assert a == sorted(a, reverse=True) and a[0] > 0.95 and 0.5 <= a[-1] < 0.6


def test_mixing_parts_does_not_help():
    R = load("modules")
    lev = lambda n, m: np.mean([h[1] for r in R if r["name"] == n and r["mutation"] == m for h in r["history"][15:]])
    for m in (3e-4, 1e-3, 3e-3):
        assert lev("whole parts", m) < lev("none", m)
