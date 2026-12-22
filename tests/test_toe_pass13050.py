"""Pass 13050: partner 10s per 27, triplet rotation charges, near-fixed-point hierarchy, gaugino condensation."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13050():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13050.json")))
    t = d["indices_per_27"]["q'=1,M'=-1"]; assert (t["n16"], t["n10"], t["n1"]) == (0, -3, 3)
    c = d["triplet_charges"]; assert c["plus3"]["charges"] == [0, 0, 1] and c["B"]["charges"] == [1, 1, 2] and c["C"]["charges"] == [0, 2, 2]
    assert "plus3-plus3" not in d["hierarchical_pairs"] and "A-B" in d["hierarchical_pairs"]
    assert all(v["ratio"] < 1e-20 for v in d["gaugino_condensation"].values())
