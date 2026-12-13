"""Pass 12930 (Claude track): scale-invariance tests."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12930_scaleinv.json")))


def test_higgs_dilaton_inflaton_excluded():
    for r in D["higgs_dilaton_inflaton"].values():
        assert 170.8 < r["Mt_max_for_lambda_positive"] < 171.2 and r["pull_direct"] > 4 and r["172.56"] < 0


def test_forecast_not_decisive():
    fc = D["asimov_forecast"]
    assert 6 < fc["today's errors (Asimov check)"]["dchi2_lcdm"] < 9
    assert fc["final DESI + next-gen SN (BAO x0.4, SN x0.5)"]["lnB_cpl_vs_hd"] < 2.3


def test_A_unaffected():
    assert D["A_grav_shift_y1.0"]["delta_m2_over_mh2"] < 0.01
