"""Pass 13062: Green-Schwarz with both E8 factors."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13062():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13062.json")))
    assert d["b_E6"] == [[-2, -1]] and d["b_E7"] == [[1, -3]] and d["n_j"] > 0 and d["H0"] == 208
