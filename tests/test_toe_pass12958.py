"""Pass 12958 (Claude track): clustered centres, two-loop onset, EIII index check."""
import json, os
from fractions import Fraction
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(n):
    return json.load(open(os.path.join(ROOT, "data", n)))

def test_clustered_centres_fail():
    d = load("toe_pass12958_clustered_centres.json")
    for key in ("O1_coefficients", "chain_coefficients"):
        assert max(v["P_all7"] for v in d[key].values()) < 0.01
    ratios = [v["medians"]["mu/mc"] for v in d["O1_coefficients"].values()]
    assert max(ratios) / min(ratios) < 2  # light pair locked together, independent of r
    assert d["best_independent_radius_bands_O1"]["P_all7"] < 0.02

def test_two_loop_onset_gap():
    d = load("toe_pass12958_onset_two_loop.json")
    lo, hi = d["summary"]["gap_dex_range_thresholds_0p5_to_2"]
    assert 0.2 < lo < hi < 2 and d["summary"]["Mt_sensitivity_gap_1"] < 0.1

def test_eiii_index_never_three():
    H = [1, 2, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 10, 11]
    def chi(k):
        r = Fraction(1)
        for h in H:
            r *= Fraction(k + h, h)
        return r
    vals = [abs(chi(q - 6)) for q in range(-15, 16)]
    assert 3 not in vals and chi(1) == 27 and chi(2) == 351
