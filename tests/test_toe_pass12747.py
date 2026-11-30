"""Pass 12747."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = {m: json.load(open(os.path.join(ROOT, "data", f"explore_pass12747_joint_{m}.json"))) for m in ("LCDM", "w0wa", "Bprime")}
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12747_round.json")))


def test_w0wa_reproduces_desi_and_beats_bprime():
    w = J["w0wa"]
    assert -0.95 < w["mean"][3] < -0.75 and w["mean"][4] < -0.2
    d_w = J["LCDM"]["chi2_best"] - w["chi2_best"]; d_b = J["LCDM"]["chi2_best"] - J["Bprime"]["chi2_best"]
    assert d_w > d_b > 0


def test_lcdm_and_w0wa_converged():
    for m in ("LCDM", "w0wa"):
        assert max(J[m]["rhat"]) < 1.05


def test_bprime_pays_lensing():
    assert J["Bprime"]["parts"]["lens"] > J["w0wa"]["parts"]["lens"] + 1


def test_floor_falls_with_partner_mass():
    f = [r["floor"] for r in R["yprime_floor_vs_mass"]["rows"]]
    assert all(a > b for a, b in zip(f, f[1:])) and 0.36 < f[-1] < 0.40
