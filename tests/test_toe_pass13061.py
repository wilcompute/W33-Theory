"""Pass 13061: no bounded symmetric stationary point with the short-torus stabiliser."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13061():
    assert json.load(open(os.path.join(ROOT, "data", "toe_pass13061_ds.json"))) == []
