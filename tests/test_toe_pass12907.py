"""Pass 12907 (Claude track): kappa tolerance + no-go, FCC-hh odds recomputed, hybrid dark matter, DW theorem note."""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_kappa_no_go_and_tolerance():
    k = J("toe_pass12907_kappa.json")
    assert k["no_go"]["ZN_forbidding_S3"] == [] and k["no_go"]["ZNR_allowing_the_three"] == []
    t = k["tolerance"]
    assert t["0.0"]["frac_orb"] > 0.75 and t["0.03"]["frac_orb"] < 0.5 and t["0.07"]["F_orb"] < 0.25
    assert 0.06 < k["planck_kappa_eff_per_c"] < 0.08


def test_fcc_odds():
    out = subprocess.run([sys.executable, os.path.join(ROOT, "analysis", "toe_pass12907_fcc.py")], capture_output=True, text=True, timeout=900)
    assert out.returncode == 0, out.stderr[-2000:]
    f = J("toe_pass12907_fcc.json")
    r = {(x["M_VL"], x["truth"], x["sigma"]): x for x in f["rows"]}
    assert 3 < r[(2200.0, "hybrid", 0.017)]["BF_hybrid_over_Bprime"] < 15 and r[(3000.0, "hybrid", 0.005)]["BF_hybrid_over_Bprime"] > 1e4
    assert max(r[(3000.0, "hybrid", 0.017)]["posterior_hybrid_over_Bprime"]) < 1


def test_dark_matter():
    out = subprocess.run([sys.executable, os.path.join(ROOT, "analysis", "toe_pass12907_dm.py")], capture_output=True, text=True, timeout=300)
    assert out.returncode == 0, out.stderr[-2000:]
    d = J("toe_pass12907_dm.json")
    assert d["gravitino"]["n_window"] == 0
    ax = d["axion"]; assert 15 < ax["dm_factor"]["post-inflation"] / ax["dm_bino"] < 30
    assert 0.010 < ax["evidence"]["axion, post-inflation"][0] < 0.013


def test_note():
    t = open(os.path.join(ROOT, "analysis", "NOTE_DW_PSEUDO_GOLDSTONE_NO_GO.md"), encoding="utf-8").read()
    assert "d_μ + 3" in t and "Δ(27)" in t
