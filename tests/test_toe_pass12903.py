"""Pass 12903 (Claude track): pseudo-Goldstone hybrid two-loop/prior/channel checks, evidence ledger, the other track's 3+2 vacuum."""
import json, math, os, subprocess, sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_so10_two_loop_and_control():
    d = J("toe_pass12903_so10.json"); ref = J("toe_pass12902_so10.json")
    tl = d["two_loop"]
    assert abs(tl["one_loop_frac"] - ref["scan"]["frac_abs_delta_lt_0p5"]) < 1e-12
    for v in tl["by_vector_coefficient"].values():
        assert 0.5 < v["frac_lt_0p5"] < 0.6 and abs(v["shift_median"]) < 0.05 and v["shift_p95"] - v["shift_p05"] < 0.45


def test_so10_channels_no_hyperk_signal():
    c = J("toe_pass12903_so10.json")["channels"]["by_channel"]
    for ch, v in c.items():
        assert v["frac_excluded_among_unifying"] == 0.0
        assert v["min_with_unification"] > 5 * v["limit"]
    assert c["e+pi0"]["frac_unifying_inside_HK"] == 0.0 and c["nubar K+"]["frac_unifying_inside_HK"] == 0.0
    assert c["e+pi0"]["min_with_unification"] > 1e35


def test_channel_formula_limits():
    """the channel function: k2 = 0 reproduces the Pass 12717 normalisation; X' only adds to e+pi0, nu pi+, K0 e+"""
    src = open(os.path.join(ROOT, "analysis", "toe_pass12903_so10.py"), encoding="utf-8").read()
    s0 = src.index("VUD, VUS"); s1 = src.index("def thr2")
    g = {"math": math, "aGinv": 23.16}; exec(src[s0:s1], g)
    t0 = g["channels"](1e16, None); t1 = g["channels"](1e16, 1e16); tinf = g["channels"](1e16, 1e30)
    assert abs(t0["e+pi0"] - 1.6e34 * (23.16 / 25) ** 2) < 1e20
    assert abs(tinf["e+pi0"] / t0["e+pi0"] - 1) < 1e-9 and abs(t1["nubar K+"] / t0["nubar K+"] - 1) < 1e-12
    assert t1["e+pi0"] < t0["e+pi0"] and t1["nubar pi+"] < t0["nubar pi+"] / 3.9 and t1["K0 e+"] < t0["K0 e+"]


def test_evidence_ledger():
    e = J("toe_pass12903_evidence.json")
    assert 0.2 < e["hybrid"]["F_range"][0] < e["hybrid"]["F_central"] < e["hybrid"]["F_range"][1] < 0.6
    assert e["hybrid"]["evidence_W15"][1] < 0.0035 and 0.8 < e["A"]["K_range"][0] < e["A"]["K_range"][1] < 0.95
    t = e["table"]["15"]
    assert t["hybrid"][1] < t["A"][0] < t["A"][1] < t["B'"][0]


def test_e6_3plus2_vectors():
    out = subprocess.run([sys.executable, os.path.join(ROOT, "analysis", "toe_pass12903_e6_3plus2.py")], capture_output=True, text=True, timeout=300)
    assert out.returncode == 0, out.stderr[-2000:]
    d = J("toe_pass12903_e6_3plus2.json")
    assert d["unbroken"]["dim"] == 12 and d["unbroken"]["hypercharge_ok"]
    assert d["stage_counts"] == {"broken_by_A_alone": 62, "broken_by_x_y_alone": 54}
    assert -2.2 < d["shift_range"][0] < -2.0 and abs(d["shift_range"][1]) < 1e-3
    assert abs(d["rho_cross"]["1"] - 3.0) < 0.01 and abs(d["rho_cross"]["0.1"] - d["rho_cross"]["10"]) < 1e-6
