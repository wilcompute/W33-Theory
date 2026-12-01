"""Pass 12756."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12756_round.json")))


def test_two_ring_patch():
    h = R["hyperbolic_two_ring"]
    assert h["tiles"] == 41 and h["boundary"] == 85 and h["pure"] and h["centre_min_interval"] < 43


def test_page_curves():
    for k in ("HaPPY_54_one_ring", "random_graph"):
        pc = R["page_curves"][k]["S"]
        assert pc[0] == 0 and abs(pc[-1]) < 1e-9 and max(pc) <= R["page_curves"][k]["N"] / 2 + 0.5
    assert max(R["page_curves"]["HaPPY_54_one_ring"]["S"]) <= max(R["page_curves"]["random_graph"]["S"])


def test_hl_lhc_reach():
    h = R["hl_lhc"]
    assert 1750 <= h["discovery_reach"] <= 2250 and h["exclusion_reach"] >= h["discovery_reach"]
