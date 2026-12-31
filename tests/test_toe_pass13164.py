"""Pass 13164: many grains with size as clock, clusters, glue, matter, strength"""
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
D = lambda n: json.load(open(os.path.join(ROOT, "data", f"toe_pass13164_{n}.json")))


def test_attraction_is_newton_in_the_weak_limit():
    from toe_pass13164_grains import blobs, newton, solve

    G, E, N = 1e-4, [], []
    for d in (0.2, 0.5):
        b = blobs(20, [(0.25, 0.5, 0.5), (0.25 + d, 0.5, 0.5)], 0.08)
        K2, p, left = solve(b[0] + b[1], G=G)
        assert left < 1e-7 and abs((p**6).mean() - 1) < 1e-9
        E.append(K2 / (24 * np.pi * G))
        N.append(newton(b, (1, 1), G))
    assert E[0] < E[1] and abs((E[0] - E[1]) / (N[0] - N[1]) - 1) < 0.01


def test_error_shrinks_with_gravity_and_many_grains():
    q = D("pull")
    e = [1 - np.mean(p["share"]) for p in q["pairs"]]
    assert 0 < e[0] < e[1] < e[2] and 5 < e[1] / e[0] < 15
    assert all(m["worst"] < 0.01 for m in q["many"])


def test_dented_doughnuts_and_flat_shape():
    from toe_pass13164_grains import bend

    g = np.zeros((3, 3, 12, 12, 12))
    x = np.arange(12) / 12
    f = 1 + 0.05 * np.cos(2 * np.pi * x)[:, None, None]  # shape f^4 x flat has bend -8 f'' / f^5
    for k in range(3):
        g[k, k] = f**4
    R, lap, root = bend(g)
    assert abs(R + 8 * (-0.05 * 4 * np.pi**2 * np.cos(2 * np.pi * x))[:, None, None] / f**5).max() < 1e-4 * abs(R).max()
    assert all(r["lowest"] < 0 for r in D("clock")["doughnut"])


def test_quantum_grains():
    q = D("quantum")
    assert all(abs(r["chance"] - 1) < 1e-9 for r in q)
    assert q[0]["close"] > 1.4 * q[1]["close"]
    s = [r["same_as_size_clock"] for r in q if "same_as_size_clock" in r]
    assert s == sorted(s) and s[0] > 0.999


def test_clusters_refuse_one_unit():
    c = D("sky")
    assert [c["clusters"]["points"][k] for k in ("14", "100", "200", "400", "600")] == [20, 18, 20, 15, 11]  # as in the legend of the paper
    assert abs(c["clusters"]["slope"] - 0.51) < 0.05 and c["clusters"]["unit"] > 15 * 1.2e-10
    assert c["depth"]["range"][1] < 0.2 * c["clusters"]["unit"]
    assert c["age"]["follows_growth"]["chi2"] < 6 < 20 < c["age"]["no_change"]["chi2"]


def test_strength():
    s = D("strength")
    assert abs(s["at_Planck"]["number"] - 55) < 1 and [round(r["one_over_light_everyday"]) for r in s["from_border"]] == [87, 97, 111]


def test_glue_group():
    """the table of two blocks stays unitary with product of determinants 1, and matter 0 gives the old world of light"""
    from toe_pass13164_glue import det, tidy

    r = np.random.default_rng(0)
    B = r.normal(size=(2, 2)) + 1j * r.normal(size=(2, 2))
    tidy(B, 2)
    assert abs(B @ B.conj().T - np.eye(2)).max() < 1e-12 and abs(abs(det(B)) - 1) < 1e-12
    q = {r["t"]: r for r in D("matter_8_0_1")}
    assert q[1.0]["ratio"] > 0.6 and abs(q[1.02]["ratio"] - 0.33) < 0.04


def test_one_price_gives_the_order_of_nature():
    r = [q for n in ("glue_6_1", "glue_6_2", "glue_6_3", "glue_6_4") for q in D(n) if q["b"] > 1.52]
    assert len(r) >= 6
    for q in r:
        assert abs(q["number"]["ratio"] - q["free_ratio"]) < 2.5 * q["number"]["ratio_err"] and q["weak"]["ratio"] > q["number"]["ratio"]
    assert [q["colour"]["ratio"] for q in r if q["b"] == 1.9][0] > 0.8
    assert abs(np.mean([q["alpha"] for q in r if q["b"] <= 1.6]) - 0.15) < 0.015


def test_births_by_age_do_not_help():
    t = {(q["order"], q["seed"]): q["texts"] for q in D("together")}
    assert t["late", 3] > t["ages", 3] and t["late", 4] > t["ages", 4]
