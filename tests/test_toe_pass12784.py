"""Pass 12784."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_qutrit_coulomb_window():
    M = L("explore_pass12784_qlink_mc.json")
    g = {(r["L"], r["K"]): r for r in M}
    assert abs(g[(6, 1.0)]["S_T_qmin"] - g[(10, 1.0)]["S_T_qmin"]) < 0.03                      # Coulomb: L-independent
    assert g[(10, 1.5)]["S_T_qmin"] < g[(6, 1.5)]["S_T_qmin"] < 0.1 and g[(10, 2.0)]["S_T_qmin"] < 1e-3
    assert all(r["S_L_qmin"] == 0 for r in M)                                                   # Gauss law
    K = L("explore_pass12784_qlink_kc.json")
    for k in (1.0, 1.2, 1.4):
        c = [r for r in K if r["K"] == k and r["L"] == 12]
        assert abs(c[0]["mean_e2"] - c[1]["mean_e2"]) < 0.005                                   # no hysteresis
    k14 = {r["L"]: r["S_T_qmin"] for r in K if r["K"] == 1.4 and r["start"] == "cold"}
    k15 = {r["L"]: r["S_T_qmin"] for r in K if r["K"] == 1.5 and r["start"] == "cold"}
    assert k14[12] > 0.1 and k15[12] < k15[8] < 0.05


def test_lr_scale_brackets_quartic_zero():
    S = L("explore_pass12784_lr_sensitivity.json")
    assert all(5e9 < r["v_R"] < 5e10 and abs(r["mismatch"]) < 0.02 for r in S)
    ps = [r for r in S if r["bidoublets"] == 1 and r["Delta_L"]]
    assert all(2.4e34 < r["tau_p_years"] < 1e35 for r in ps)
