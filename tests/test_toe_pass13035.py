"""Pass 13035: no rotation-invariant Z2 holonomy; Casimir behaviour at omega."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def test_pass13035():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13035.json")))
    inv = d["rotation_invariant_characters"]; assert inv["2"] == [[0, 0]] and [1, 1] in inv["3"]
    r = d["casimir_ring"]; assert r["periodic"]["kind"] == "minimum" and r["Z3 (1,1)"]["kind"] == "maximum" and r["Z2 (1,0)"]["kind"] == "not an extremum"
