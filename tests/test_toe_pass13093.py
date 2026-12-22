import json, math, os, sys
R = os.path.join(os.path.dirname(__file__), ".."); sys.path[:0] = [os.path.join(R, "analysis"), os.path.join(R, "papers", "toe")]
F = os.path.join(R, "research", "flavour_check")
import toe_pass13093 as P
def test_curves_unique():
    assert [(c["c1D"], c["genus"], c["lam"]) for c in P.curves(3)] == [(1, 0, 1.5), (2, 0, .5)]
    assert [(c["c1D"], c["genus"], c["lam"]) for c in P.curves(4)] == [(1, 0, 1.)]
    assert [(c["c1D"], c["genus"], c["lam"], c["max_c1sq"]) for c in P.curves(5)] == [(1, 1, .5, 1)]
def test_bound_and_parity():
    assert P.bound(1500) > -1e-12; w, u = P.class_a(); assert w < 1e-12 < u
def test_step_and_join():
    o = json.load(open(os.path.join(F, "nome_predict.json"))); f = o["fits"]; assert abs(f[0]["step"] - 2 * math.pi) < .025 and f[1]["chi2"] - f[0]["chi2"] < 1
    j = json.load(open(os.path.join(F, "join_couplings.json")))["rows"]; assert abs(j["Standard Model only (control)"]["at"][2] - 45) < 1; assert j["left-right, no partners"]["scale"] is None and j["left-right + fitted partners"]["at"][2] < 36
def test_paper_ledger():
    import build; assert build.check() == []
