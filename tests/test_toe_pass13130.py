"""Pass 13130: checks of the new results on small, quick cases."""
import json, pathlib, sys
import numpy as np, pytest
ROOT = pathlib.Path(__file__).parents[1]; sys.path.insert(0, str(ROOT / "analysis"))


def data(n): return json.load(open(ROOT / f"data/toe_pass13130_{n}.json"))


def test_weight_proof():
    from toe_pass13130_weight import proof, angle, d
    i, l1, mo, gr, A, B = proof(); assert i == 0 and l1 == 0
    assert [str(x.subs(d, 3)) for x in (mo, gr, A, B)] == ["2/3", "2", "4/3", "-2/3"]
    assert A.subs(d, 1) == 1; assert angle()[0] == 0


def test_weight_lattice(): assert abs(data("weight")["lattice"][-1]["motion_with_total"] - 2 / 3) < .005


@pytest.mark.parametrize("a4,lim", [(lambda t: ((1 + t) / 2)**4, 0.), (lambda t: t**2, .75 / 8)])
def test_count(a4, lim):
    from toe_pass13130_count import balance
    assert abs(balance(a4, 2., 1e4, 300) - lim) < .002


def test_interval_volume_flat():
    from toe_pass13130_count import between
    T, r = 1., .3; assert float(between(lambda t: 1. + 0 * t, np.array([[0.]]), 1., np.array([[r]]), np.array([[T - r]]))[0, 0]) == pytest.approx(np.pi / 24 * (T * T - r * r)**2)


def test_size():
    R = [r for r in data("size3") if r["N"] == 1600]; m = lambda n: np.mean([[x[n] for x in r["rows"][:4]] for r in R], 0); s = lambda n: np.polyfit(np.log([.2, .3, .4, .5]), np.log(m(n)), 1)[0]
    assert s("own") < .7 and .9 < s("tick") < 1.6


def test_stay():
    R = data("stay"); alive = lambda k, K, law: sum(np.mean(r["history"][50:], 0)[0] > .05 for r in R if (r["kind"], r["stay_symbols"], r["law"]) == (k, K, law))
    assert all(alive("inert", K, l) == 0 for K in (1, 2, 4, 8) for l in ("double", "chance")); assert alive("stay", 2, "double") == 8 and alive("stay", 8, "chance") == 0


def test_stay_replays():
    from toe_pass13130_stay import one
    r = [q for q in data("stay") if (q["kind"], q["stay_symbols"], q["law"], q["seed"]) == ("stay", 2, "double", 0)][0]; assert np.allclose(one(("stay", 1e-5, 0, 3, 2, "double"))["history"], r["history"][:3])


def test_moving_replays():
    from toe_pass13130_moving import one
    r = [q for q in data("moving") if (q["period"], q["start"], q["seed"]) == (900, 7, 0)][0]; assert np.allclose(one((3, 7, 0, 2))["history"], r["history"][:2])


def test_one_text_solves_both_versions():
    from toe_pass13129_rate import lv
    x = np.array([7, 2, 4, 13, 0, 11, 6, 0, 5, 12, 6, 0, 0, 11, 12, 13]); assert lv(x, False) == 5 and lv(x, True) == 5


def test_novel_middle_care():
    c = lambda m: np.mean([np.mean(r["history"][160:], 0)[1] for r in data("novel") if r["period"] in (3000, 12000) and r["start"] == m]); assert 2 < c(0) < c(7) < 3.2
