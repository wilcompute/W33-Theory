"""Pass 13122: worlds run backwards, first copier, cliff, census of small laws, event-counted time, gap."""

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def load(name):
    return json.loads((ROOT / "data" / f"toe_pass13122_{name}.json").read_text())


def test_world_runs_backwards_past_empty_stores():
    from toe_pass13115_soup import ANC, L
    from toe_pass13122_film import back, forth

    m, R = 8, 5
    N = m * m
    f = np.arange(N) % 4 == 0
    S = np.zeros((N, L), np.int64)
    S[f] = ANC
    z = f.astype(np.uint64)
    P, ptr, H = np.zeros((N, R, L), np.int64), np.zeros(N, np.int64), np.zeros(N, np.int64)
    S0, z0 = S.copy(), z.copy()
    forth(S, H, P, ptr, z, m, 0, 60, 0.2, 1e-2)
    assert (ptr > R).any() and not (S == S0).all()
    back(S, H, P, ptr, z, m, 0, 60, 0.2, 1e-2)
    assert (S == S0).all() and (z == z0).all()
    assert not P.any() and not ptr.any() and not H.any()


def test_stored_films_and_first_copier():
    d = [r for r in load("film") if "start_recovered" in r]
    assert len(d) == 8 and all(r["start_recovered"] for r in d)
    coin = [r for r in d if r["kind"] == "coin"]
    assert len(coin) == 6 and min(r["best_skill"] for r in coin) > 4.8
    assert all(r["first_copiers"] == 40 for r in coin)
    assert sum(r["final_copiers"] < 0.005 for r in coin) == 4


def test_two_edges():
    d = load("cliff")

    def n(kind, wipes):
        return sum(r["late_skill"] > 3 for r in d if r["kind"] == kind and r["wipe"] in wipes)

    assert n("skilled", (0.24, 0.25)) == 22 and n("plain", (0.24, 0.25)) == 6
    assert n("skilled", (0.26,)) == n("plain", (0.26,)) == 0


def test_three_sevenths_of_small_laws_copy():
    # colour x copies iff (x,0) or (0,x) -> (x,x); count positions of the preimages of (1,1) and (2,2)
    pairs = [(a, b) for a in range(3) for b in range(3) if (a, b) != (0, 0)]
    hit = total = 0
    for p in pairs:
        for q in pairs:
            if p != q:
                total += 1
                hit += p in ((1, 0), (0, 1)) or q in ((2, 0), (0, 2))
    assert hit * 7 == total * 3
    assert abs(load("census")["with_copier"] - 3 / 7) < 1e-12


def test_event_time():
    d = load("time")
    err = []
    for p in (0.3, 0.03, 0.003):
        q = np.mean([r["speed_and_ticks"] for r in d["dilation"] if r["p"] == p], 0)
        err.append(np.abs(q[:, 1] / q[0, 1] - np.sqrt(1 - q[:, 0] ** 2)).max())
    assert err[0] > err[1] > err[2] and err[2] < 0.03
    b = np.array([r["middle"]["border"] for r in d["soup"]])
    assert b.mean() < -4 * b.std() / np.sqrt(11)
    t = {k: np.mean([r["ticks"][k] for r in d["soup"]]) for k in ("alive", "spent")}
    assert t["alive"] > 10 * t["spent"]


def test_gap_closes_quadratically():
    d = {r["layers"]: r["gap"] for r in load("gap") if r["places"] == 3}
    assert abs(d[32] / d[64] - 4) < 0.05
