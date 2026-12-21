"""Pass 13032: linear breaking off the hexagonal torus; vortex zeros on clock orbits with equal complementary profiles."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def test_pass13032():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13032_deform.json")))
    r = {x["eps"]: x for x in d["deform"]}
    assert r[0]["rot60_residual"] < 1e-12 and 5e-4 < r[0.001]["rot60_residual"] < 1e-3 and all(x["rot180_residual"] < 1e-12 for x in d["deform"])
    v = d["vortices"]["2"]; assert v["same_y"] and v["x_offsets"] == [0.0, 0.3333, 0.6667]
    p = v["profiles"][0]; assert p[2] == 0 and abs(p[0] - p[1]) < 1e-3
