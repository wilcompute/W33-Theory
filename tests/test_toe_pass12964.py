"""Pass 12964 (Claude track): hypercharge trace lemma and Belle II recipe."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12964_round.json")))

def test_trace_lemma():
    t = D["traces_over_27"]
    assert t["tr(Y chi)"] == "0" and t["tr(Y psi)"] == "0" and t["tr(chi psi)"] == "0" and t["tr(Y Y)"] == "5"
    assert D["chi_psi_constant_on_SU5_multiplets"] and D["Y_varies_inside_SU5_multiplets"]

def test_belle_recipe_monotone():
    v = list(D["belle_evidence_factor"].values())
    assert v[0] == 1.0 and all(a >= b for a, b in zip(v, v[1:])) and v[-1] == 0.0
    assert 0.3 < D["belle_evidence_factor"]["1e-06"] < 0.45
