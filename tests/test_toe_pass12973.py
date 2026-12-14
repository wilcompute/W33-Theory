"""Pass 12973 (Claude track)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12973_round.json")))

def test_np_lifting_scale():
    m = [v["m_D_GeV"] for v in D["np_lifting"].values()]
    assert min(m) > 1e5 and max(m) > 1e14

def test_SO_moves_little():
    so = D["SO_forecast"]
    assert abs(so["odds_after_SO_null"] - so["odds_now"]) / so["odds_now"] < 0.05

def test_unique_three_family_homogeneous_NK():
    g = {k: v["gens"] for k, v in D["homogeneous_NK"].items()}
    assert [k for k, v in g.items() if v == 3] == ["F12 flag"] and g["CP3"] == 2
