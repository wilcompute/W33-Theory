"""Pass 12917 (Claude track): sqrt(v M_Pl) coincidence in both conventions, watcher decisive mode, Belle II draft."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_coincidence_both_conventions():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass12917_round.json")))
    r = {(x["convention"].split()[0], x["alpha_s"]): x for x in d["coincidence"]}
    assert abs(r[("non-reduced", 0.118)]["Mt_needed"] - 172.57) < 0.03      # control: Passes 12696/12723
    assert abs(r[("reduced", 0.118)]["Mt_needed"] - 172.80) < 0.03


def test_watcher_decisive_flag():
    s = open(os.path.join(ROOT, "scripts", "watch_mu0_inputs.py"), encoding="utf-8").read()
    assert "--decisive" in s and "mesogenesis" in s and "haloscope" in s


def test_belle2_draft():
    t = open(os.path.join(ROOT, "analysis", "DRAFT_MESSAGE_BELLE2_CONTACT.md"), encoding="utf-8").read()
    assert "not sent" in t.lower() and "scaling estimate" in t
