import json, os, sys
R = os.path.join(os.path.dirname(__file__), ".."); sys.path[:0] = [os.path.join(R, "analysis"), os.path.join(R, "papers", "toe")]
import toe_pass13101_mirrors as M
def test_one_number():
    O = [o for o in json.load(open(os.path.join(R, "research", "flavour_check", "delta_ratio.json"))) if o["sign"] == -1 and o["chi2"] < 6]; c = [o["xd2_over_r"] / o["xu"]**2 for o in O]; assert len(c) == 4 and 2.38 < min(c) and max(c) < 2.45
def test_rank(): assert M.lowrank() == {"7x7, 9 fields": 5, "7x7 symmetric, 6 even fields": 5, "3x3, 9 fields": 1, "3x3 symmetric, 6 even fields": 1, "3x3, 3 fields": 2}
def test_cascade(): assert all(sum(M.run((s, 1, 0))[1]) < 8 for s in (1, 2, 3))
def test_ledger():
    import build; assert build.check() == []
