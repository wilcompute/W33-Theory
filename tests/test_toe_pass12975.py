"""Passes 12974-12975 (Claude track)."""
import json, os
from fractions import Fraction as F
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load = lambda n: json.load(open(os.path.join(ROOT, "data", n)))

def test_kappa_classification():
    g = load("toe_pass12975_kappa.json")["groups"]
    assert all(v["function_of_kappa_only"] for v in g.values())
    for k in ("SU(5)", "flipped SU(5)", "SO(10)", "E6"): assert g[k]["kappa_allowed"] == ["0"]
    for k in ("SM", "left-right 3221", "Pati-Salam 422", "trinification 333"): assert len(g[k]["kappa_allowed"]) == 12

def test_su5_identity_by_hand():
    for a, b in ((F(1, 3), F(0)), (F(5, 6), F(1, 2)), (F(0), F(0))):  # Q(u) + Q(e) - 2 Q(Q) = -(a+b)
        assert (-a / 3) + (-b) - 2 * (a / 3) == -(a + b)

def test_three_families():
    d = load("toe_pass12975_kappa.json")
    assert d["families_kappa_third"]["selected"] == [3] and d["families_kappa_third"]["per_family_class_mod9"] == 6  # -3 mod 9
    assert d["families_allowed_by_order_of_kappa"]["1/3"] == [3]

def test_higgs_parity_top_mass_and_triplet_control():
    d = load("toe_pass12975_higgs_parity.json"); a, t = d["doublets"]["predicted_Mt"], d["triplets"]["predicted_Mt"]
    assert abs(a["Mt"] - 172.70) < 0.05 and a["M_U"] > 1e16 and not a["excluded_by_SuperK"]
    assert t["excluded_by_SuperK"] and abs(d["error_budget"]["pull vs PDG 2026"]) < 1
    assert 0.4 < d["error_budget"]["total sigma(M_t) without incomplete multiplets"] < 0.9

def test_instanton_lattice():
    d = load("toe_pass12974_round.json")["instanton_lattice"]
    assert d["n_solutions_with_any"] == 24 and d["n_with_effective_curve"] == 8
