"""Pass 12911 (Claude track): Belle II reach, B' double count, information ranking."""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _d():
    out = subprocess.run([sys.executable, os.path.join(ROOT, "analysis", "toe_pass12911_round.py")], capture_output=True, text=True, timeout=600)
    assert out.returncode == 0, out.stderr[-2000:]
    return json.load(open(os.path.join(ROOT, "data", "toe_pass12911_round.json")))


def test_belle2_and_bprime():
    d = _d()
    b = d["belle2"]
    assert 0.2 < b["10 ab-1|background-limited|g=1"]["coverage"] < 0.3 and b["50 ab-1|background-free|g=3"]["coverage"] > 0.98
    f = d["Bprime_factors"]
    assert abs(f["B_drop"][0] / f["B_keep"][0] - 4) < 1e-9 and 0.15 < f["odds_drop"] < 0.22 and 0.65 < f["odds_keep"] < 0.85


def test_information_ranking():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass12911_round.json")))
    rows = d["outcomes_info"]["double count removed (adopted)"]["rows"]
    assert rows[0]["experiment"].startswith("FCC-hh") and rows[-1]["experiment"].startswith("HL-LHC")
    assert all(0 <= x["info_bits"] <= 1 for x in rows)


def test_note():
    t = open(os.path.join(ROOT, "analysis", "NOTE_A_VS_BPRIME_2030S.md"), encoding="utf-8").read()
    assert "rebuilt in Pass 12911" in t and "0.62 bit" in t
