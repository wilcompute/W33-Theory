"""Pass 13034: Epstein extrema at omega; vortex translation commutes with the rotation, the x-translation does not."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def test_pass13034():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13034.json")))
    c = d["casimir"]; assert c["periodic"]["E_omega"] < c["periodic"]["E_i"] and c["periodic"]["E_omega"] <= c["periodic"]["grid_min"][0] + 1e-9
    assert c["anti_both"]["E_omega"] >= c["anti_both"]["grid_max"][0] - 1e-9
    assert d["vortex_translation_vs_rotation"][0] < 1e-10 and d["x_translation_vs_rotation"][0] > 0.1
