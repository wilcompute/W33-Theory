"""Pass 12787."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_delta_R_higgses_code_phi_does_not():
    P = L("explore_pass12787_phases.json")
    breakers = [(r["field"], r["Z3_charge"]) for r in P["scalar_charges"] if r["breaks_U1X_if_condensed"]]
    assert ("Delta_R", 1) in breakers and ("Delta_L", 1) in breakers and not any(f == "Phi" for f, _ in breakers)
    assert all(r["X"] == "0" for r in P["scalar_charges"] if r["field"] == "Phi" and r["Q"] == "0")


def test_lrsm_scan_necessary_not_sufficient():
    S = L("explore_pass12787_phases.json")["lrsm_scan"]
    assert S["bounded_without_necessary"] == 0 and S["bounded_given_necessary"] < 0.8
