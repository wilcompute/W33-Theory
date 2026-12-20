import json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass13013_{n}.json")))
def test_no_singlet_arrow():
    import toe_pass13013_so10 as S
    rng = np.random.default_rng(8); n = 3; F = rng.normal(size=(9, 9)); A = np.zeros((9, 9), complex); A[:3, 3:6] = 1j * S.AX([1, 2, .5]); M = np.kron(F + F.T + A + A.T, np.eye(10)); t = [rng.normal(size=(3, 3)) for _ in range(n)]
    for k in "ql": m = S.light(t, M, k); assert np.linalg.norm(m) > 0 and np.linalg.norm(m - m.T) < 1e-9 * np.linalg.norm(m)
def test_b_minus_l_arrow_only_for_quarks(): d = load("so10"); assert d["one 10, with 45 and 54: down"] > .1 and d["one 10, with 45 and 54: lepton"] < 1e-12 and d["pair, with 45 and 54: lepton"] < 1e-12
def test_loops():
    import toe_pass13013_so10 as S
    L = S.loops(); xu = L["norm_U"]; assert abs(L["norm_D"] - 1) < 1e-9 and abs(L["leg45"]["q"] / xu - 1.5) < 1e-9 and abs(L["vertex_qD_total"] / xu + 2) < 1e-9 and abs(L["leg45"]["l"] / xu - 1.125) < 1e-9 and abs(L["vertex_lDelta_total"] / xu + 1.5) < 1e-9 and abs(L["leg10"]["l"] - 1) < 1e-9
def test_equal_coupling_fit(): b = [o[1][0] for o in load("min_free") if o[1]]; assert min(o["chi2"] for o in b) < 2.5 and all(2.4 < abs(o["c"]) < 2.7 for o in b if o["xd"] == .3)
def test_pure_54_fails(): assert min(o["chi2"] for o in load("fit_real") if abs(o["c"]) == 1.5) > 300
def test_lepto_top(): e = load("extra"); assert e["4e+12"]["Mt"][1] < 172.1 and e["9e+10"]["eps_max"] < 1e-9
def test_family_group():
    import toe_pass13013_family as F
    a, b, n, o = F.run(); assert (a, b) == (192, 32) and len(o) == 1 and o[0] == {1: 1, 2: 9, 3: 8, 4: 6}; assert len(load("extra")["octads"]["images"]) == 6
