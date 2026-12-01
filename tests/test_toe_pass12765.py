"""Pass 12765."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12765_round.json")))


def test_multi_output_constants():
    m = R["multi_output"]["rows"]
    assert m["direct sum (12 rows)"]["logical_w3"] == 150 and abs(m["direct sum (12 rows)"]["eps_out_per_output"] - 6.25) < 1e-9
    assert m["generation-coupled (8 rows)"]["eps_out_per_output"] > 6.25


def test_nusmeft_map_complete():
    assert all(r["nuSMEFT"] != "?" for r in R["nusmeft_map"]["rows"]) and len(R["nusmeft_map"]["rows"]) == 6


def test_codec_energy():
    e = R["equaliser_vs_coding"]
    assert e["ratio"][0] > 10


def test_flavour_filters_no_ckm_pass():
    assert R["flavour_filters"]["summary"]["CKM_pass"] == 0
