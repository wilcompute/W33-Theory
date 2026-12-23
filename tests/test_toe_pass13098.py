import json, os, sys
R = os.path.join(os.path.dirname(__file__), ".."); sys.path[:0] = [os.path.join(R, "analysis"), os.path.join(R, "papers", "toe")]
import toe_pass13098_flux as X, toe_pass13098_e8 as E, toe_pass13098_run as G
J = lambda *p: json.load(open(os.path.join(R, *p)))
def test_flux():
    for n, roots in ((2, 2), (3, 8), (4, 20)): assert X.table(n)[(0, 3)] == roots and all(u == 4 * x + 3 for x, u in X.table(n))
    assert X.coupling(1) == dict(n_U=3, rank=3)
def test_e8():
    p = E.polar(E.roots()); assert (p["nonsingular"], p["singular"], p["ranks"], p["frames"]) == (120, 135, [1, 135, 1575, 2025, 270], 2025)
    assert p["ranks"] == [E.N(4, k, 2) for k in range(5)] and J("data", "toe_pass13098_e8.json")["dP8_norm_counts"] == {"0": 1, "2": 240, "4": 2160}
def test_fits():
    b = min(J("research", "flavour_check", "u_only.json"), key=lambda q: q[0]); assert b[0] < 4.5 and abs(b[1]["gamma"] - 64.1) < .2
    s = J("research", "flavour_check", "power_running.json")["scan"]; assert min(o[3] for o in s if o[0] == 2) > 100 and max(o[3] for o in s if o[0] == 1) < 5
def test_loops(): assert abs(G.flat(1) - 7.09) < .01 and 5.8 < G.flat(1, .55, 2) < 6
def test_ledger():
    import build; assert build.check() == []
