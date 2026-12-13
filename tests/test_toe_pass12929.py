"""Pass 12929 (Claude track): Higgs-dilaton vs CPL on Planck priors + DESI DR2 + Pantheon+."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12929_hd_fit.json")))


def test_fit_values():
    assert 6 < D["delta_chi2"]["cpl_vs_lcdm"] < 8 and 2 < D["delta_chi2"]["hd_free_vs_lcdm"] < 3.5
    assert 0.03 < D["hd_free"]["theta"][3] < 0.1  # thawing prefers w0 > -1 (sign-fixed run)


def test_not_decisive():
    lb = D["log_bayes"]
    assert lb["cpl_vs_hd_bound"] < 0 and 14 < lb["dchi2_needed_for_lnB_2p3_vs_hd_bound"] < 18
