import json, math, os, sys
R = os.path.join(os.path.dirname(__file__), ".."); sys.path[:0] = [os.path.join(R, "analysis"), os.path.join(R, "papers", "toe")]
D = lambda n: json.load(open(os.path.join(R, "data", n)))
def test_up_masses():
    import toe_pass13096_up as U; ph, up, dn = U.result()
    assert up == 0 and U.sp.simplify(dn.det()) == 0 and ph[1, 1] == U.v * U.w / U.S and U.broken()[0] != 0
def test_ladder():
    import toe_pass13096_ladder as L; z = L.levels(1.25, 3); assert all(abs(b - a - 2 * math.pi) < 1e-3 for a, b in zip(z, z[1:])) and 4.6 < z[0] < 4.65
def test_symmetric_point_and_couplings():
    f = D("toe_pass13096_fermat.json"); assert min(f["rank_D"]) == 5 and f["rank_all"] == 7
    o = next(o for o in D("toe_pass13096_up.json") if o["nb"] == 1 and o["mu"] == 3e16); assert (max(o["inv"]) - min(o["inv"])) / o["inv"][2] < .065
def test_ledger():
    import build; assert build.check() == []
