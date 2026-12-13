"""Pass 12913 (Claude track): mu0 with 2025 inputs, A's axion mass band, ULA windows, ledger prior sweep."""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_mu0_and_axion_band():
    d = J("toe_pass12913_round.json")
    g = d["mu0"]["grid"]
    assert abs(g["172.8|0.118"] / 2.48e10 - 1) < 0.02 and g["172.56|0.1183"] > g["172.8|0.118"] * 3
    a = d["A_axion_mass"]; assert 150 < a["median"] < 260 and a["p16"] < 100 and a["p84"] > 500 and 0.55 < a["any_planned"] < 0.75


def test_ula_windows():
    u = J("toe_pass12913_round.json")["ula"]
    assert 0.06 < u["factor_windows"] < u["factor_full"] < 0.13


def test_ledger_sweep():
    out = subprocess.run([sys.executable, os.path.join(ROOT, "analysis", "toe_ledger.py")], capture_output=True, text=True, timeout=300)
    assert out.returncode == 0, out.stderr[-2000:]
    L = J("toe_ledger.json"); s = L["prior_sweep"]
    assert s["n"] >= 972 and s["p16"] < s["median"] < s["p84"] and 0.5 < s["frac_A_ahead"] < 0.95      # sweep enlarged in Pass 12914; A quality factor in Pass 12937 lowers it to ~0.60
    assert abs(L["A"]["evidence"][0] - 0.0285) < 5e-4  # 12937 quality charge reverted in 12938; 0.0259 -> 0.0285 at PDG 2026 M_t slope (Pass 12960)


def test_writeup():
    t = open(os.path.join(ROOT, "analysis", "WRITEUP_QUARTIC_ZERO_A_VS_BPRIME.md"), encoding="utf-8").read()
    assert "64–658" in t and "Belle II" in t
