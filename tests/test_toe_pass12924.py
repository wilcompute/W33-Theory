"""Pass 12924 (Claude track): gravitational Higgs-mass shift derivation and carriers."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12924_derivation.json")))


def test_prescription_II_vanishes():
    assert D["one_loop"]["II Dirac fermion"] == "0" and D["one_loop"]["II real scalar"] == "0"


def test_supertrace_signs():
    assert D["one_loop"]["I Dirac fermion"].startswith("M**4*xi") and D["one_loop"]["I real scalar"].startswith("-M**4*xi")


def test_pq_quarks_fail_gauge_naturalness():
    assert D["gauge_two_loop"]["ratio_to_mh2"] > 1e10
    r = D["pq_unification"]["15 Dirac quarks, radial PQ scalar decoupled"]
    assert 172.6 < r["Mt_0p1180"] < 172.75
