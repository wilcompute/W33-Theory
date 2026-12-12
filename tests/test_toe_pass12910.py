"""Pass 12910 (Claude track): baryogenesis density convention, Belle II coverage, n_s tension."""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _d():
    return json.load(open(os.path.join(ROOT, "data", "toe_pass12910_round.json")))


def test_run_and_baryogenesis():
    out = subprocess.run([sys.executable, os.path.join(ROOT, "analysis", "toe_pass12910_round.py")], capture_output=True, text=True, timeout=900)
    assert out.returncode == 0, out.stderr[-2000:]
    b = _d()["baryogenesis"]
    assert 0.07 < b["A"]["success"] < 0.11 and 0.8 < b["factors"]["A"] < 1.4
    assert 1.1 < b["factors"]["Bprime"]["1e-05"] < b["factors"]["Bprime"]["0.0001"] < 2.2


def test_belle2_coverage():
    c = _d()["belle2_coverage"]
    assert c["BR<=1e-04|inclusive ~1e-7"] > 0.95 and 0.25 < c["BR<=1e-05|exclusive 3e-6 (50 ab^-1)"] < c["BR<=1e-04|exclusive 3e-6 (50 ab^-1)"] < 0.7


def test_ns():
    n = _d()["ns_tension"]
    assert n["CMB-SPA + DESI"]["instant"] < -5 and -2.5 < n["SPT + Planck"]["instant"] < -1.5
