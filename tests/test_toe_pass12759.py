"""Pass 12759."""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12759_round.json")))
F = json.load(open(os.path.join(ROOT, "data", "explore_pass12759_cssfair.json")))


def test_fair_golay_duel():
    assert F["qutrit"]["pseudo_threshold"] > F["qubit"]["pseudo_threshold"] > 0.05
    assert F["qutrit"]["table"] == 243 and F["qubit"]["table"] == 2048  # perfect codes: complete syndrome tables


def test_tetracode_gl23():
    assert R["tetracode_symmetry"]["monomial_automorphisms"] == 48 and R["tetracode_symmetry"]["code_size"] == 9


def test_bus_energy_ordering():
    b = R["bus_energy"]["rows"]
    assert b["PAM3 no full swing"]["energy_per_bit"] < b["PAM3 iid (0, 1/2, 1)"]["energy_per_bit"] < b["NRZ (0, 1)"]["energy_per_bit"]
    assert abs(b["PAM3 no full swing"]["bits_per_symbol"] - math.log2(1 + math.sqrt(2))) < 1e-9


def test_hardware_radix():
    h = R["hardware_radix"]
    assert h["rows"]["3"]["eps_per_bit"] > h["rows"]["2"]["eps_per_bit"] and h["implied_exponent"] > 3


def test_figures_exist():
    for f in R["figures"] + ["analysis/figures/pass12759_golay_fair.png"]:
        assert os.path.exists(os.path.join(ROOT, f))
