import json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass13007_{n}.json")))
def test_clean_fit_recomputed():
    import toe_pass13007_clean as C
    c, sg, S, x = load("clean_variants")["('u', (1, 1))"][0]; r = C.res(np.cbrt(x), np.array(S), "u", [1, 1], C.target(0)); assert abs((r ** 2).sum() - c) < 1e-6 and c < 1.6
def test_only_one_placement(): assert all(v[0][0] > 3000 for k, v in load("clean_variants").items() if k != "('u', (1, 1))")
def test_control(): c = [r[1] for r in load("control")]; assert len(c) == 200 and min(c) > 5
def test_predictions(): m = load("predict")["mc"]; assert abs(m[0][0] - .2248) < .0005 and abs(m[3][0] - 63.6) < .3 and m[3][1] < .6
def test_factor_three():
    f = load("joint_fit"); assert f["3"][0][0] < 10.2 and f["3"][1][0] < 4 and all(f[k][1][0] > 800 for k in ("1/3", "1/2", "2/3", "1", "3/2", "2", "4")); r = load("joint_control"); assert len(r["random"]) == 64 and sum(v <= r["data"] for v in r["random"]) == 1
def test_dirac_neutrinos_fail(): assert min(r[k][0] for r in load("lepton_dirac") for k in ("dirac_1", "dirac_0")) > 1000
def test_e6_singlet_coupling(): e = load("e8"); assert e["2,-2"] == [1, 1, 1] and e["3,-3"] == [1, 1] and e["rank_2"] == 10
def test_rival(): assert 3 < load("stech")["4"][0][0] < 5 and load("e6fit")["1"][0][0] > 1000
def test_two_component_theorem():
    # gradient of l1 aSa + l2 aS^2a under rotations has components a_i a_j (s_i-s_j)(l1 + l2(s_i+s_j)); three nonzero a with distinct s cannot all vanish
    import sympy as sp
    s = sp.symbols("s1:4"); a = sp.symbols("a1:4"); l1, l2 = sp.symbols("l1 l2"); S = sp.diag(*s); v = sp.Matrix(a); M = l1 * S + l2 * S * S; K = (v * v.T * M - M * v * v.T)
    for i, j in ((0, 1), (0, 2), (1, 2)): assert sp.expand(K[i, j] - a[i] * a[j] * (s[j] - s[i]) * (l1 + l2 * (s[i] + s[j]))) == 0
