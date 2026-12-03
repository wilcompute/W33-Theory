"""Pass 12788."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_ps_does_not_lose_to_lr():
    C = L("explore_pass12788_chain.json")["chain"]
    assert abs(C["best_SU3_colour_holonomy"] - 1.0292) < 1e-3 and C["best_SU4_PS_holonomy"] <= C["best_SU3_colour_holonomy"]


def test_portal_sign_theorem():
    P = L("explore_pass12788_chain.json")["portal_sign"]
    assert P["negative_portal_copositive_when_lamSM_negative"] == 0 and P["positive_portal_copositive"] > 0
