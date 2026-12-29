import json, sys
from pathlib import Path

import numpy as np

A = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "analysis"))
D = lambda n: json.loads((A / f"data/toe_pass13125_{n}.json").read_text())


def test_balance():
    d = D("balance"); assert d["shift_coefficient"] == [["4"]] and d["moving_G00"] == "0" and d["missing_area_over_l4_G"] == "4*pi/15"
    assert d["static_solution"] == [dict(beta="1", delta="1", gamma="1")] and d["free_ripples_at_frequency_over_k"] == {"1.0": 2, "0.7": 0, "1.3": 0, "0.0": 0}


def test_capacity_law_needs_surface_term():
    d = D("capacity"); assert abs(d["kappa"] - .295) < .001; q = d["first_law"][0]; assert abs(q["ratio"] - 1) < .01 and q["ratio_energy_only"] > 50


def test_capacity_fresh():
    from toe_pass13125_capacity import shell
    _, o = shell((2, 300, (8,), (.01,))); assert abs((o[8, .01] - o[8, 0.]) / (o["K", 8, .01] + o["F", 8, .01]) - 1) < .02


def test_ticks():
    R = D("ticks")["chains"]; m = lambda v, k: np.mean([r["chain"] for r in R if r["v"] == v and r["ticks_per_particle"] == k]); assert all(abs(m(v, k) - m(0., k)) < 1.6 for v in (.6, .8) for k in (.2, 1., 5.))
    from toe_pass13125_ticks import jitter
    a, b = jitter(.2, n=8000, steps=1000); assert abs(a / b - 1) < .06


def test_copier_needs_all_three():
    R = D("job"); f = lambda m: [r["exact"] for r in R if (r["mode"], r["triples"], r["wipe"]) == (m, 4, .003)]
    assert min(f("look+mark")) > .3 and all(max(f(m)) < .03 for m in ("circle", "line", "look", "line+wait", "look+wait", "line+mark"))


def test_finished_copy_stays():
    from toe_pass13125_job import act
    p = np.array([7, 2, 4] * 4 + [13, 11, 14, 12]); out = []
    for mode in (0, 1):
        q = np.zeros(16, np.int64); a = b = 0
        for _ in range(8): a, b, _ = act(p, q, a, b, mode)
        out.append(bool((q == p).all()))
    assert out == [False, True]
