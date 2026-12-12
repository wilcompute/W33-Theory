"""Pass 12904 (Claude track): Yukawa two-loop term, lattice channels + lifetime erratum, DW splitting no-go beyond Z10, 3+2 vacuum 27 pairs."""
import json, math, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda n: json.load(open(os.path.join(ROOT, "data", n)))
run = lambda s: subprocess.run([sys.executable, os.path.join(ROOT, "analysis", s)], capture_output=True, text=True, timeout=900)


def test_yukawa_two_loop():
    y = J("toe_pass12904_hybrid.json")["yukawa_two_loop"]
    assert y["n"] == 600
    pert = y["by_coupling_cut"]["1.0"]
    assert pert["shift_p90_abs"] < 0.35 and min(pert["frac_light"], pert["frac_heavy"]) > 0.45
    full = y["by_coupling_cut"]["3.0"]
    assert full["shift_p90_abs"] > 1.5 and max(full["frac_light"], full["frac_heavy"]) < full["frac_gauge2"]


def test_lattice_and_erratum():
    L = J("toe_pass12904_hybrid.json")["lattice"]
    assert abs(L["correction_factor_adopted"] - 6.25) < 1e-9
    assert 20 < L["correction_factor_lattice"][0] < L["correction_factor_lattice"][1] < 40
    r = L["ratio_lattice"]["1.1"]
    assert abs(r["n->e+pi-"] - 0.5) < 1e-9 and 1.0 < r["nubar pi+"] < 1.2 and 50 < r["nubar K+"] < 100
    e = J("toe_pass12904_hybrid.json")["erratum"]
    assert e["e6_650_78"]["below_SK_before"] == 8 and e["e6_650_78"]["below_SK_after"] == 7
    assert e["so10_min_unifying"]["e+pi0"] > 1e36


def test_A_juno():
    a = J("toe_pass12904_hybrid.json")["A_juno"]
    assert abs(a["K_NO"] + a["K_IO"] - 2) < 1e-12 and a["K_IO"] > 1 > a["K_NO"]


def test_dw_no_go():
    out = run("toe_pass12904_zn.py"); assert out.returncode == 0, out.stderr[-2000:]
    z = J("toe_pass12904_zn.json")
    assert z["no_go"]["ZNR_compatible"] == [] and z["no_go"]["theorem_counterexamples"] == 0
    assert z["singlet_escape"]["n"] == 0 and z["product_Z2xZN"]["n"] == 0
    c = z["control_quality_without_X"]
    assert c["n_ge_11_without_X"] > 0 and c["max_without_X"] >= 11 > c["max_with_X"]


def test_3plus2_pairs():
    out = run("toe_pass12904_e6_3plus2.py"); assert out.returncode == 0, out.stderr[-2000:]
    d = J("toe_pass12904_e6_3plus2.json")
    assert d["x_pair_massless"]["n"] == 2 and d["x_pair_massless"]["universal"] and d["y_pair_massless"]["universal"]
    assert len(d["A_levels"]) == 8 and 0.15 < d["scan"]["frac_abs_lt_0p5"] < 0.35
    assert -1.2 < d["scan"]["min"] < -1.0 and 0.8 < d["scan"]["max"] < 1.0
