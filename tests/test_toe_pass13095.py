import json, math, os, sys
R = os.path.join(os.path.dirname(__file__), ".."); sys.path[:0] = [os.path.join(R, "analysis"), os.path.join(R, "papers", "toe")]
D = lambda n: json.load(open(os.path.join(R, *n.split("/"))))
def test_swap_parity():
    import toe_pass13095_index as X; assert X.invariant_rank() == 3
    for o in D("data/toe_pass13095_swap.json"): assert o["dims"] == [9, 7, 7, 1] and (o["n_even"], o["n_odd"]) == (6, 3) and o["D_even_symmetric"] and o["D_odd_antisymmetric"] and o["H_even"] == [6, 3, 0] and o["H_odd"][:2] == [0, 0]
def test_unification_and_ladder():
    import numpy as np, toe_pass13095_unify as U
    a, mx, ml = U.solve(3e16); A = np.array(U.J.inv(3e16)); lam = lambda M: 1 + 21 * math.log(3e16 / M)
    assert np.allclose(A + (U.X * lam(mx) + U.LQ * lam(ml)) / (12 * math.pi), a * U.g) and 1e16 < mx < 2e16 and 1e15 < ml < 2e15
    l = D("research/flavour_check/ladder_step.json"); assert abs(l["s0"] - 1.00624) < 1e-5 and l["fits"][0]["chi2"] < 4 < l["fits"][2]["chi2"]
def test_ledger():
    import build; assert build.check() == []
