"""Pass 13119: one law everywhere allows quiet beginnings; repair, thrift, one static state without a schedule."""

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def load(name):
    return json.loads((ROOT / "data" / f"toe_pass13119_{name}.json").read_text())


def test_same_law_gives_quiet_beginning_on_square_with_diagonal():
    from toe_pass13119_quiet import arrow, four, grow, ham

    r = np.random.default_rng(5)
    links = [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2)]
    J, h = r.normal(size=(3, 3)), r.normal(size=3)
    H = ham(4, links, [J] * 5, h)
    H2 = ham(4, links, [r.normal(size=(3, 3)) for _ in links], h)
    for t in four(J):
        assert 3.7 < grow(H, arrow(t), 4, (5e-3, 1e-2))[1] < 4.3
        assert grow(H2, arrow(t), 4, (5e-3, 1e-2))[1] < 3


def test_stored_exponents():
    d = load("quiet")["small"]
    assert sum(len(x["same"]) for x in d) == 36
    assert all(3.8 < e < 4.1 for x in d for e in x["same"])


def test_repair_lifts_and_mixing_does_not():
    R = load("repair")
    lev = lambda n, m: [np.mean([h[1] for h in r["history"][15:]]) for r in R if r["name"] == n and r["mutation"] == m]
    for m in (1e-3, 3e-3):
        assert min(lev("repair", m)) > max(lev("plain", m))
        assert np.mean(lev("mixing", m)) < np.mean(lev("plain", m)) + 0.1


def test_greed_evolves_though_thrift_lasts():
    R = load("frugal")
    span = lambda n: [r["lifespan"] for r in R if r["name"] == n]
    assert min(span("only junk, 1/15")) > 7 * max(span("evolving, common pantry"))
    assert all(r["at_pages_left"]["5"][3] > 0.95 for r in R if r["name"] == "evolving, common pantry")


def test_static_state_without_schedule():
    d = load("inside")
    assert d["static"]["norm"] < 1e-12
    for r in d["runs"]:
        h = np.array(r["history"])
        late = h[h[:, 0] >= 5]
        assert np.ptp(h[:, 5] + h[:, 6]) < 1e-9 and late[:, 4].mean() < late[:, 2].mean()
