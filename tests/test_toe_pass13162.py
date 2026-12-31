"""Pass 13162: only three price lists survive"""
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
D = lambda n: json.load(open(os.path.join(ROOT, "data", f"toe_pass13162_{n}.json")))


def miss(q, how):
    F, g, r = np.array(q["F"]), np.array(q["green"]), np.arange(len(q["F"]))
    x = dict(law=-g, log=np.log(r + 1e-9), line=r)[how]
    s = slice(2, 8)
    return np.std(F[s] - np.polyval(np.polyfit(x[s], F[s], 1), x[s])) / np.std(F[s])


def test_two_sides_for_every_price_list():
    for p in "124":
        free, tied = D(f"pull_{p}_16_1.35"), D(f"pull_{p}_16_1.75")
        assert miss(free, "law") < 0.06 and miss(free, "log") > 0.25 and miss(free, "line") > 0.4
        assert miss(tied, "line") < 0.07 and miss(tied, "law") > 0.3


def test_border_charges_and_unit_weight():
    from toe_pass13162_border import MeV, wein

    q = D("border")
    assert np.allclose(q["mean"], q["known"], rtol=0.04)
    assert 19 < MeV < 21 and 59 < wein < 61


def test_worm_against_exact_sum():
    """tiny world, strong price: neighbour weight = e^-t (1 + 4 e^-2t + ...)"""
    from toe_pass13162_noise import axis, run

    t = 2.5
    h = axis(run(4, 1.0, t, 40000, 200, 1, 5)[0], 4)
    x = np.exp(-t)
    assert abs(h[1] / h[0] / (x + 4 * x**3) - 1) < 0.06


def test_gravity_is_electric_minus_three():
    for n in (300, 500):
        q = D(f"shape_{n}_1")
        s = -3 / q["step0"]["gravity"]
        assert q["overlap_with_whole_size"] > 0.999 and abs(q["step1"]["gravity"]) < 1e-9
        assert abs(q["step2"]["gravity"] * s - 5) < 0.6 and abs(q["step3"]["gravity"] * s - 12) < 2.2
        a = q["all_signs"]
        assert q["stretch_signs"] == [n - 5, 1] and a[0] == n - 5 and a[2] == 3 * n - 6 and a[1] == q["lengths"] - 4 * n + 10 + 1  # waves and the size


def test_colour_keeps_its_string():
    r = D("border")["shape_ratio"]
    light = [r[f"light {b}"][0] for b in ("1.05", "1.2", "2.0")]
    assert max(light) < 0.33 and min(r[f"colour {b}"][0] for b in ("2.2", "2.3", "2.4", "2.5")) > 0.45


def test_own_light():
    import toe_pass13162_own as o

    q = D("own")
    for a, b, l in zip(q["equal"], q["opposite"], q["law"]):
        assert abs(a["push"] / l - 1) < 0.02 and abs(b["push"] / l + 1) < 0.02
    R = o.world([[9, 12, 12.5], [15, 12, 12.5]], (1, -1), 60.0, [[0, -0.3, 0.1], [0, 0.3, 0]], 0.5, 6, 2)
    assert max(z["message"] for z in R) < 1e-13


def test_fast_geometry():
    from toe_pass13162_births import CU, second, slow

    A = np.random.default_rng(1).normal(size=(50, 5, 5))
    G = (A * CU.ETA) @ A.transpose(0, 2, 1)
    x, y = slow(G), second(G)
    assert (abs(x - y).max((1, 2)) / abs(x).max((1, 2))).max() < 1e-7
