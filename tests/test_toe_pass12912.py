"""Pass 12912 (Claude track): second DM component, ledger regeneration, haloscope gap, early tests."""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
run = lambda s: subprocess.run([sys.executable, os.path.join(ROOT, "analysis", s)], capture_output=True, text=True, timeout=600)


def test_round():
    out = run("toe_pass12912_round.py"); assert out.returncode == 0, out.stderr[-2000:]
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass12912_round.json")))
    assert 0.08 < d["second_dm"]["dm_factor_ULA"] < 0.14 and 0.18 < d["second_dm"]["psi_share"][0] < 0.2
    assert abs(d["prior_sensitivity"]["range_factor"]["[1e-4,1] (ledger)"] - 0.34) < 0.01


def test_ledger_reproduces_and_ties():
    out = run("toe_ledger.py"); assert out.returncode == 0, out.stderr[-2000:]
    L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))
    a = L["A"]["evidence"]; h = L["hybrid (closed)"]["evidence"]; b = L["B'"]["evidence"]
    assert abs(a[0] - 0.0285) < 5e-4 and abs(a[1] - 0.0419) < 5e-4          # control: Pass 12910 A (12937 quality charge reverted in 12938); post-JUNO ordering (12959) and PDG 2026 M_t slope (12960), rule a
    assert abs(h[0] - 0.0019) < 2e-4 and abs(h[1] - 0.0038) < 2e-4          # control: Pass 12909 hybrid
    assert 0.0003 < b[0] < b[1] < 0.06 and 0.7 < L["odds_A_Bprime"] < 1.8  # B' lower edge 0.0045 -> 0.0006 by ACT DR6 lensing on the ULA branch (Pass 12971)  # B' radion charged in Pass 12941          # ledger updated in Passes 12913-12914          # B' lower edge moved to 0.0097 with the ULA windows (Pass 12913)


def test_information_order():
    L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))
    i = L["information_bits"]
    halo = next(v for k, v in i.items() if k.startswith("haloscopes"))      # key renamed in Pass 12913
    assert i["Belle II inclusive 10 ab-1"] > halo


def test_notes():
    t = open(os.path.join(ROOT, "analysis", "NOTE_BELLE2_INCLUSIVE_MESOGENESIS.md"), encoding="utf-8").read()
    assert "channel-summed" in t.lower() and os.path.exists(os.path.join(ROOT, "analysis", "TOE_LEDGER.md"))
