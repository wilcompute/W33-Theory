"""Pass 13133: quick checks."""

import glob
import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "analysis"))


def data(n):
    return [json.load(open(p)) for p in sorted(glob.glob(str(ROOT / f"data/toe_pass13133_{n}.json")))]


def test_limit_shape():
    from toe_pass13133_cone import lpp

    q, n = 0.1, 1500
    G = lpp(q, n, 3)
    for v in (0.0, 0.6):
        a, b = round(n * (1 + v) / 2), round(n * (1 - v) / 2)
        want = (q * n + 2 * np.sqrt(q * a * b)) / (1 - q)
        assert abs(G[a, b] / want - 1) < 0.06


def test_cone_sharpens():
    w = [np.mean([r["wrong"] for r in data(f"cone_grid_{s}_2500_*")]) for s in (100, 200, 400)]
    assert w[0] > 1.4 * w[1] > 1.9 * w[2]
    from toe_pass13133_cone import net

    R, dt, dx, T, d = net("line", 1000, 300, 3)
    assert R[(np.abs(dx[..., 0]) > 2 * dt) & (dt > 60)].mean() == 0 and R[(np.abs(dx[..., 0]) < 0.5 * dt) & (dt > 60)].mean() > 0.999


def test_smooth_space_has_the_edge_law():
    from toe_pass13133_smooth import total

    a, b = total(3, 412, 0.4, False, 0.1)[1], total(3, 822, 0.4, False, 0.1)[1]
    assert abs(np.log(b / a) / np.log(822 / 412) - 0.5) < 0.06


def test_blind():
    r = data("blind")[0]
    assert abs(r["4,0.5"][0] - r["4,0.5"][2]) < 2 * r["4,0.5"][1] and r["3,0.5"][0] > 1.2 * r["3,0.5"][2]


def test_learning():
    R = [r for f in data("learn_*") for r in f]
    n = lambda m, g: sum(r["history"][-1][2] > 0.5 for r in R if (r["m"], r["gap"]) == (m, g))
    assert [n(1, 0), n(2, 0), n(4, 0), n(8, 0), n(1, 3), n(0, 0)] == [0, 4, 3, 6, 6, 6]


def test_teaching_triple():
    from toe_pass13133_learn import table

    U = np.unique(table(6), axis=0)
    X, Y = np.divmod(np.arange(256), 16)
    A = U == ((3 * X + 2 * Y) % 16) ^ X
    fit = A[:, [15 * 16 + 15, 5 * 16 + 2, 4 * 16 + 3]].all(1)
    assert fit.any() and A[fit].all()


def test_map():
    from toe_pass13133_map import read, recomb, world

    r = np.random.default_rng(0)
    N, nb, D = world(2)
    X = r.integers(0, 2, (N, 500)).astype(np.int8)
    recomb(X, nb, 300, 0.01, 1)
    q = read(X, D, 8, r)
    assert 1.9 < q["dim"] < 2.4 and q["map_match"] > 0.85
