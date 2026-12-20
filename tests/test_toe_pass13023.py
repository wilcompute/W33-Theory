"""Pass 13023: Clifford selection of the mass shapes, physical loop functions, corrections, GST null."""
import json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
def load(p): return json.load(open(os.path.join(ROOT, p)))
def test_clifford_selection():
    import toe_pass13023_clifford as C
    w = C.w; inv = C.invariants
    lep = inv([("b",), ("b",), ("b", w)]); qk = inv([("b",), ("b",), ("b", w), ("u", 1, -1)]); m = inv([("b",), ("b",), ("b",)])
    assert C.contains(lep, C.absE) and not C.contains(lep, C.dlt) and len(lep) == 1
    assert C.contains(qk, C.eps) and len(qk) == 1 and C.contains(m, C.dlt) and len(m) == 1
def test_character_consistent():
    d = load("data/toe_pass13023_clifford_check.json"); assert d["chi(D)=w"] == dict(order=162, clashes=0)
def test_loop_functions():
    d = load("data/toe_pass13023_loopfns.json")
    assert d["S | both"]["tolerance"] >= 1 and d["random Hermitian | both"]["tolerance"] < 1e-4 and d["|a|o | both"]["tolerance"] > 1e-3
def test_corrections_and_null():
    c = load("data/toe_pass13023_corr_phys.json"); assert c["ttt"]["p95"] < 1.2e-10 / 50
    g = load("research/flavour_check/gst_null.json"); assert g["A"]["n"] == 1000 and g["A"]["below5"] < 50 and g["B"]["below_data"] < 50
