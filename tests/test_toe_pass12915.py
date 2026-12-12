"""Pass 12915 (Claude track): radion pricing, ledger policy, watcher recompute, haloscope note."""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_radion():
    out = subprocess.run([sys.executable, os.path.join(ROOT, "analysis", "toe_pass12915_round.py")], capture_output=True, text=True, timeout=120)
    assert out.returncode == 0, out.stderr[-2000:]
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass12915_round.json")))
    assert all(4e-3 < r["m_r_min_eV"] < 8e-3 and 3e12 < r["mu_s_min_eV"] < 5e12 for r in d["heavy_radion"])
    assert all(x["m_r_eV"] < 1e-20 for x in d["natural_radion"])


def test_ledger_policy():
    t = open(os.path.join(ROOT, "analysis", "TOE_LEDGER.md"), encoding="utf-8").read()
    assert "Change policy (Pass 12915)" in t


def test_watcher_recompute_control():
    out = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "watch_mu0_inputs.py"), "--mt", "172.80"], capture_output=True, text=True, timeout=300)
    assert out.returncode == 0, out.stderr[-2000:]
    j = json.loads(out.stdout[out.stdout.index("{"): out.stdout.rindex("}") + 1])
    assert 180 < j["m_a_median"] < 230 and 0.4 < j["coverage"]["ALPHA"] < 0.55


def test_haloscope_note():
    t = open(os.path.join(ROOT, "analysis", "NOTE_HALOSCOPE_200_330_UEV.md"), encoding="utf-8").read()
    assert "200–330" in t and "single-photon" in t
