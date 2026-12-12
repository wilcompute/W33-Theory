"""Pass 12916 (Claude track): measurement-application tool and consolidated request."""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
run = lambda *a: subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "apply_measurement.py"), *a], capture_output=True, text=True, timeout=300)


def _json(out):
    return json.loads(out.stdout[out.stdout.index("["): out.stdout.rindex("]") + 1])


def test_belle2_null_and_signal():
    j = _json(run("--belle2-null", "1e-6"))
    assert 0.3 < j[0]["factor_Bprime"] < 0.45 and j[0]["odds_after"] > j[0]["odds_before"]
    j = _json(run("--belle2-null", "1e-12")); assert j[0]["factor_Bprime"] < 0.01


def test_haloscope_and_fsigma8():
    j = _json(run("--haloscope-null", "20", "700", "1e-15"))
    assert j[0]["factor_A"] < 0.4
    j = _json(run("--fsigma8", "0.0", "0.01")); assert j[0]["factor_A"] == 1.0 and j[0]["factor_Bprime"] < 0.1


def test_request_note():
    t = open(os.path.join(ROOT, "analysis", "CROSS_TRACK_12916_CONSOLIDATED_REQUEST.md"), encoding="utf-8").read()
    assert "ρ" in t and "TOE_LEDGER.md" in t
