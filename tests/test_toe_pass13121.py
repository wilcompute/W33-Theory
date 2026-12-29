"""Pass 13121: neighbour law with local clocks, self-made dice, uniform beginnings, mixing between equals, savings."""

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def load(name):
    return json.loads((ROOT / "data" / f"toe_pass13121_{name}.json").read_text())


def test_local_clock_state_is_at_rest():
    from toe_pass13121_local import exact

    e = exact(4, 3)
    assert e["norm_H_Psi"] < 1e-12 and e["most_uneven"] >= 2 and e["cuts"] == 18


def test_shifted_beginning_has_same_weights():
    from toe_pass13119_quiet import ham

    r = np.random.default_rng(3)
    J, h = r.normal(size=(3, 3)), r.normal(size=3)
    V = np.linalg.eigh(ham(3, [(0, 1), (1, 2), (2, 0)], [J] * 3, h))[1]
    q = r.normal(size=(3, 2)) + 1j * r.normal(size=(3, 2))
    q /= np.linalg.norm(q, axis=1)[:, None]
    w = [abs(V.conj().T @ np.kron(np.kron(q[a], q[b]), q[c])) ** 2 for a, b, c in ((0, 1, 2), (1, 2, 0), (1, 0, 2))]
    assert np.allclose(w[0], w[1], atol=1e-10)
    assert abs(w[0] - w[2]).max() > 1e-3


def test_unique_beginning_is_uniform():
    for r in load("uniform"):
        if r["level_gap"] > 1e-6:
            assert r["not_a_shift"] == 0
            assert r["beginnings_found"] == (1 if r["beginning"] == "uniform" else r["sites"])


def test_uniform_local_world_learns_and_cliff():
    R = [r for r in load("local")["runs"] if r["kind"] == "tasks"]
    a = [r["best_skill"] for r in R if r["wipe"] == 0.2 and r["moves"] == 0 and r["dice"] == "self-made"]
    b = [r["best_skill"] for r in R if r["wipe"] == 0.3]
    assert len(a) == 4 and min(a) > 4.5 and len(b) == 8 and max(b) < 2.5


def test_self_made_dice_match_fresh():
    R = [r for r in load("local")["runs"] if r["kind"] == "types" and r["advantage"] and r["reserve"] >= 10]
    for v in (10, 100):
        m = [np.mean([r["best_share"] for r in R if r["dice"] == d and r["reserve"] == v]) for d in ("fresh", "self-made")]
        assert abs(m[0] - m[1]) < 0.03


def test_mixing_and_savings():
    R = load("mixing")
    lev = lambda n, m: [np.mean([h[1] for h in r["history"][15:]]) for r in R if r["name"] == n and r["mutation"] == m]
    wins = [a > b for m in (3e-4, 1e-3) for a, b in zip(lev("exchange, equal partner", m), lev("none", m))]
    assert sum(wins) == 7
    for r in load("savings"):
        assert max(h[2] for h in r["history"]) > 0.8
