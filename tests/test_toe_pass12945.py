"""Pass 12945 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12945_flavour.json")))


def test_fn_recovered_parallel_fails():
    b = D["best_additive"]
    assert b["P"] > 0.1 and tuple(b["Q"]) == (3, 2, 0)
    assert D["best_with_parallel_12_symmetry"]["P"] < 0.005 and D["anarchy"] < 0.005


def test_geometric_row_not_evidence():
    assert D["geometric_row"]["p_best_of_three"] > 0.2


def test_neutrino_reading():
    for v in D["neutrino_reading"].values():
        assert v["P_NO_like"] > 0.1 and v["P_IO_like"] < 0.01
