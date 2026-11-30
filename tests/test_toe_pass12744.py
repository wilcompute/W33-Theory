"""Pass 12744."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "explore_pass12744_round.json")))


def test_camb_anchor_sane():
    a = D["camb_anchor"]
    assert 146 < a["rd"] < 148.5 and 1089 < a["zstar"] < 1091


def test_anchored_bao_prefers_small_fbeta_large_b2f_fails():
    rows = D["cmb_anchored_bao"]["best_by"]
    lcdm = [r for r in D["cmb_anchored_bao"]["rows"] if r["model"] == "LCDM"][0]["chi2"]
    good = [r for r in rows if r["chi2"] < lcdm - 10]
    assert good and all(r["b2f"] <= 0.0075 for r in good)
    assert all(r["chi2"] > lcdm for r in rows if r["b2f"] >= 0.0115)


def test_des_tightens_s8():
    r = {(x["f"], x["beta"]): x for x in D["s8_des"]["rows"]}
    assert r[(0.5, 0.2)]["dchi2_total"] > r[(0.5, 0.2)]["dchi2_prev"] + 2


def test_A_overclosure_probability():
    assert all(0.4 < p < 0.9 for p in D["A_fraction"]["P_not_overclosed"].values())


def test_pam3_fec_ordering():
    s = D["pam3_fec"]["snr_dB"]
    assert s["16-QAM = PAM4 pairs (CM)"] < s["ternary code on 9 points (CM)"] < s["CM on 8-of-9 (GDDR7 map, ideal)"] < s["binary LDPC + best labelling (BICM 8-of-9)"]
