import json, os, sys
import numpy as np
R = os.path.join(os.path.dirname(__file__), ".."); sys.path.insert(0, os.path.join(R, "analysis")); J = lambda n: json.load(open(os.path.join(R, "data", "toe_pass13208_%s.json" % n)))
def test_no_string_degree_for_our_field():
    import toe_pass13208_count as T
    A, B, C = next(v for k, v in T.CASES.items() if k.startswith("ours")); assert T.left(A, B, C).tolist() == [0] and T.allowed(C, 1, 30) == []
def test_rule_is_not_empty():
    import toe_pass13208_count as T
    assert (0, 1) in T.allowed([[4, 0]], 2) and T.allowed([[3, 3]], 2) == []
def test_symmetry_forbids_relaxation():
    import toe_pass13206_complex as C
    s = C.member(np.zeros(7), np.random.default_rng(1).normal(size=800)); w = {C.Z.wt(m) for p in s.p for m in p}; p = {C.Z.wt(C.Z.add(a, b)) for f, g in zip(s.f, s.g) for a in f for b in g}; assert w == {0} and p == {1}
def test_cohomology_duality_and_index():
    import toe_pass13208_higgs as H
    for k in ((-3, -1, 2, 2), (1, 1, 0, -2), (-2, 0, 2, 0), (1, 1, 1, 1), (0, 0, 0, 0)): h = H.coh(k)[0]; assert h[0] - h[1] + h[2] - h[3] == H.ind(k) and h == H.coh([-a for a in k])[0][::-1]
    assert H.coh((0, 0, 0, 0))[0] == [1, 0, 0, 1]
def test_two_of_thirteen():
    U = [o for o in J("higgs") if o["up_tree"]]; assert len(U) == 13 and sum(o["pairs"] > 0 for o in U) == 5 and sum(o["pairs"] > 0 and o["top"] for o in U) == 2 and all(o["h"][0] != o["h"][1] for o in U)
def test_top_equals_charm():
    import toe_pass13208_price as P
    for n, m in ((2, 1), (1, 1), (1, 2)): x = P.pairs(n, m); assert abs(x[0] - x[1]) < 1e-9 * x[0]
def test_loop_equations():
    import toe_pass13208_loops as L
    q = L.row(1e6, .3, 10); l = L.L0 * 3; assert abs(l / q["tanb"] * q["d10"] ** 2 / L.MU - 1) < 1e-9 and abs(l * q["tanb"] * q["d10"] * q["d5"] / L.MD - 1) < 1e-9
def test_loops_make_four_numbers():
    d = J("loops"); assert sum(r["ok"] for r in d["rows"]) == 7 and all(x["new4"] > .05 for x in d["draws"])
def test_field_equation_improves():
    d = J("hym_1"); x = [r["deviation"] for r in d["rows"]]; assert x[0] > x[1] > x[2] and x[2] < d["inherited"][0]
def test_sections_solve_equation():
    import toe_pass13208_hym as Y
    M = Y.C.member(np.zeros(7), np.random.default_rng(1).normal(size=800)); F = Y.Field(M, 1, 15, steps=3); u = F.Q @ F.c; assert F.N == 9 and abs(np.einsum("na,nas->ns", F.f, u)).max() < 1e-9
def test_refit_checked_on_other_points():
    import glob
    L = [json.load(open(f)) for f in glob.glob(os.path.join(R, "data", "toe_pass13208_refit_*.json"))]; assert len(L) >= 4 and all("check" in x and x["worst"] <= x["hist"][0][0] + 1e-9 for x in L)
