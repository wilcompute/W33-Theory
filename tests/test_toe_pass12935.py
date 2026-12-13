"""Pass 12935 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12935_round.json")))


def test_floor_and_lean():
    lean = D["lean"]
    assert lean and all(d["N_DW"] >= 11 for d in lean) and min(d["b_prime"] for d in lean) < 1200
    assert all(d["m_a_ueV"] > 400 for d in lean[:3])


def test_two_loop_no_unification_near_planck_pole():
    for k, v in D["two_loop"].items():
        assert v["a3_minus_a12"] < -3
    for k, v in D["two_loop_poles"].items():
        assert v["scale"] is not None and 5e16 < v["scale"] < 1e19


def test_bino_and_ledger():
    assert all(20 < v["x_rh"] < 27 for v in D["bino_freeze_in"].values())
    L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))
    assert any(k.startswith("A-U1") for k in L) and abs(L["odds_A_Bprime"] - 0.80) < 0.02  # A quality factor added in Pass 12937 (was 1.10)
