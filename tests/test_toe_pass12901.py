"""Pass 12901."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(ROOT, "data", "toe_pass12901_lepto.json"), encoding="utf-8"))


def test_inverted_ordering():
    io = L["orderings"]["IO (m3 = 0)|Lambda = M_GUT"]
    assert io["frac_ge_obs"] > 0.08 and io["P_cos_alpha_pos"] - 0.5 > 20 * io["sigma"]
    assert io["mbb_ok_meV"][0] > 20 and io["mbb_ok_meV"][1] > io["mbb_prior_meV"][1] + 5
    assert abs(io["sum_mnu_meV"] - 99.3) < 0.5


def test_A_at_current_inputs():
    a, b = L["orderings"]["NO (m1 = 0)|Lambda = M_GUT"], L["orderings"]["NO (m1 = 0)|Lambda = f_a"]
    assert abs(a["frac_ge_obs"] - b["frac_ge_obs"]) < 0.01 and 1.3 < b["mbb_ok_meV"][0] < 1.6 and b["mbb_ok_meV"][2] < 3.8
    c = L["A_cosmology"]
    assert c["T_RH_min"] < c["T_RH_max"] and 5e-4 < c["y_N"] < 1e-3


E = json.load(open(os.path.join(ROOT, "data", "toe_pass12901_e6.json"), encoding="utf-8"))


def test_light_multiplet_is_weak_triplet():
    rows = E["light_multiplet"]["rows"]
    assert len(rows) == 2 and all(r["labels"] == {"C3=0.000,C2=2.000,Y6=+0.00": 3} and r["gap"] < 1e-5 for r in rows)
    assert all(t["ok"] for d in E["light_multiplet"]["deformation"] for t in d["track"])
    assert all(r["M12"] != r["M12"] for r in E["light_multiplet"]["unification"])            # nan: alpha1, alpha2 never meet


def test_gut_thresholds():
    th = E["gut_thresholds"]
    assert all(abs(r["only_650_78"]["heavy_plus_SMvector_universal"]) < 1e-6 for r in th["rows"])
    assert all(abs(r["shift_g_half_double"][0] - r["only_650_78"]["shift_delta"]) < 1e-6 for r in th["rows"])
    s = th["summary"]
    assert s["n"] == 23 and s["min"] < -10 and s["max"] > 7 and s["frac_abs_total_lt_0p5"] < 0.2


def test_no_single_coupling_removes_or_creates_leftovers():
    off = E["coupling_switch_off"]
    assert sum(v["n_QU_only"] for v in off.values()) >= 30 and all(v["n_QU_with_extra"] == 0 for v in off.values())
