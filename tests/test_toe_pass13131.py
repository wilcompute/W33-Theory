"""Pass 13131: quick checks of the new results."""
import json, pathlib, sys
import numpy as np
ROOT = pathlib.Path(__file__).parents[1]; sys.path.insert(0, str(ROOT / "analysis"))


def data(n): return json.load(open(ROOT / f"data/toe_pass13131_{n}.json"))


def test_indifference():
    q = {(r["ruler"], r["rho"]): r for r in data("why")["indifferent"]}; e, r = q["event ruler", 3e4], q["record ruler", 3e4]; assert abs(e["change"]) < .1 * abs(r["change"]); assert abs(r["change"] / r["theory"] - 1) < .2


def test_growth_two_layers():
    from toe_pass13131_why import grow
    g = grow(1e4, .1, 1.2); assert max(abs(x[1] - x[2]) for x in g) < .01


def test_start():
    from toe_pass13131_start import back, kasner
    m = back(1., .5, .5, 0); assert m["found"] and m["size_at_start"] > .5 and abs(m["constraint_error"]) < 1e-9; k = kasner(); assert k[0]["size_power"] == 0 and all(q["events_power"] > 0 for q in k); assert data("start")["smallest_size"] > 0


def test_weigh():
    from toe_pass13131_weigh import bag, lump
    assert bag() == 1; q = lump(); assert abs(q["count_reads"] / q["energy"] - 1) < 1e-4 and q["size_of_pressure"] > .3 * q["energy"]


def test_fast_kernel_agrees():
    from toe_pass13131_space import kernel, events
    from toe_pass13129_witness import comm, VOL
    for d in (2, 3, 4): X, A = kernel(events(d, 200, np.random.default_rng(3)), d, 200 * VOL[d]); assert np.allclose(1j * A, comm(X, d, 200 * VOL[d]), atol=1e-4 * abs(A).max())


def test_line():
    q = data("line"); assert q["slope_exact"] < .1 < .25 < q["slope_without_long_wave_limit"]


def test_lasting():
    from toe_pass13131_lasting import census
    assert list(census(6)) == [71, 6]
    f = lambda p: sum(np.mean([x[1] for x in r["history"][-4:]]) > .5 for r in data("lasting")["worlds"] if r["period"] == p); assert f(0) == 0 and f(900) == 8


def test_lasting_replays():
    from toe_pass13131_lasting import lv
    x = np.array([7, 2, 4, 13, 0, 11, 6, 0, 5, 12, 6, 0, 0, 11, 12, 13]); assert lv(x, False) == lv(x, True) == 5
