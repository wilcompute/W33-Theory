"""Pass 12919 (Claude track): intermediate-scale boundary numbers, open-question note, FCC-ee path."""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_gravitino_range():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass12919_round.json")))
    assert 130 < d["m32_range"][0] < 160 and 1500 < d["m32_range"][1] < 1800
    r = next(x for x in d["rows"] if x["inputs"] == "172.8|0.118"); assert abs(r["ratio_to_v_over_sqrt3"] - 1) < 0.05


def test_note():
    t = open(os.path.join(ROOT, "analysis", "NOTE_OPEN_QUESTION_MU0_SCALE.md"), encoding="utf-8").read()
    assert "ruled out" in t.lower() and "FCC-ee" in t


def test_fcc_stability_kills_all():
    out = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "apply_measurement.py"), "--mt", "170.5", "0.04"], capture_output=True, text=True, timeout=600)
    assert out.returncode == 0, out.stderr[-2000:]
    assert '"all_excluded": true' in out.stdout
