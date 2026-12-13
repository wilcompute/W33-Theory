"""Pass 12966 (Claude track)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12966_round.json")))

def test_anomaly_effective_and_higgs():
    assert D["anomaly_class_pairings_w1_w2"] == [6, 3] and D["anomaly_class_effective"]
    assert D["index0_bundles_singular"] == [True, True]
    assert D["yukawa_27cubed_singlet_products"] == [["S21", "S31"]]
    assert D["singlet_zero_mode_indices"]["S21"] == 10 and D["singlet_zero_mode_indices"]["S31"] == 8

def test_adjoints_reduce_mismatch():
    f = D["octet_triplet_fine"]["M_GUT>=1e+16"]
    assert f[2] >= 1e16 and abs(f[3]) < 1.0
