import json, os, sys
import numpy as np
R = os.path.join(os.path.dirname(__file__), ".."); sys.path[:0] = [os.path.join(R, "analysis"), os.path.join(R, "papers", "toe")]
import toe_pass13099_masses as M, toe_pass13099_norms as N, toe_pass13099_select as S
J = lambda *p: json.load(open(os.path.join(R, *p)))
def test_counts():
    assert all(v["N_U"] == v["zeros"] == 4 * v["N_X"] + 3 * k[0] for k, v in M.counts().items())
    assert abs(M.area(1, 1) / M.area_direct(1, 1) - .5) < .01
def test_three_points():
    ok = 0
    for s in range(12):
        t, b, m, D = M.sample(s)
        if len(b) == 3: ok += 1; assert abs(M.red(sum(b), t)) < 1e-9
    assert ok >= 9
def test_quintic(): v = np.mean([N.quintic(2000, s)[0][0] for s in range(3)]); assert abs(v - .1923) < .008
def test_norms():
    g = {tuple(sorted(r["m"][:8]))[-3:]: [] for r in J("data", "toe_pass13099_norms.json")["rows"]}
    for r in J("data", "toe_pass13099_norms.json")["rows"]:
        if r["sector"] == "Q": g[tuple(sorted(r["m"][:8]))[-3:]].append(r["G"])
    assert len(g[(1, 1, 1)]) == 2 and len(g[(0, 1, 2)]) == 5 and max(g[(0, 1, 2)]) < .0105 < .015 < min(g[(1, 1, 1)])
def test_select():
    assert S.roots120()["spectrum"] == {-4: 84, 8: 35, 56: 1} and all(n % 2 == 0 for n in S.bulk_down()); assert J("data", "toe_pass13099_select.json")["couplings"]["q999"] < 6
def test_step():
    o = J("research", "flavour_check", "u_only_profile.json"); f = min((x for x in o if x["step"] is None), key=lambda x: x["chi2"]); assert abs(f["steps"][0] - 6.248) < .01 and f["err"][1] > 1; assert min(x["chi2"] for x in o if x["step"] and x["step"] > 6.28) < 7
def test_ledger():
    import build; assert build.check() == []
