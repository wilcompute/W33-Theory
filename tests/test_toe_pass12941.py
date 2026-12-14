"""Pass 12941 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12941_round.json")))


def test_ma_relation_monotone():
    lo = [D["ma_Mt_relation"][k]["m_a_ueV"][0] for k in ("172.4", "172.56", "172.71", "172.8", "173.0")]
    assert lo == sorted(lo) and 150 < D["ma_Mt_relation"]["172.71"]["m_a_ueV"][0] < 260


def test_eta_and_corrections():
    assert D["eta"]["eta_generic"] > 1e6 and D["eta"]["phi_I_over_v"] < 1e-2
    c = [D["correction_table"][k]["correction_dex"] for k in ("172.0", "172.5", "173.34")]
    assert c[0] > c[1] > c[2] > 0


def test_joint_and_ledger():
    assert D["joint"]["z 3.0"]["BF_I_II"] > D["joint"]["z 0.0"]["BF_I_II"]
    L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json")))
    assert any("radion" in f["name"] for f in L["B'"]["factors"]) and 1.2 < L["odds_A_Bprime"] < 1.7  # 1.53 after ACT DR6 lensing (Pass 12971)
