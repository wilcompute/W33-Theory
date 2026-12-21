"""Pass 13031: exact geometric clock-basis S is disfavoured."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def test_geometric():
    g = json.load(open(os.path.join(ROOT, "research", "flavour_check", "geometric.json")))
    assert g["chi2"] - g["free_chi2"] > 9 and 1.5e-3 < g["eps"] < 3e-3
