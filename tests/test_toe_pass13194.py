import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13194_clock as K
import toe_pass13194_four as F
import toe_pass13194_higgs as H
import toe_pass13194_fixed as X
def setp(p): F.P = H.P = X.F.P = X.H.P = p
def test_clock():
    s = K.smallest(); assert not s[2] and not s[3] and not s[4] and s[5]; c = {K.NAME[k]: v[0] for k, v in K.charges().items()}; assert c == dict(e=1, N=2, Q=3, d=4, u=0, L=1) and all((c[k] + H.MODE[k]) % 5 == 0 for k in c)
def test_clean_case():
    setp(32003); b = F.V(**H.CASE, seed=5); assert b.check() and b.fam() == (0, 17, 2, 0) and b.dual() == [0, 2, 0]; t = [b.tens(c)[0] for c in range(5)]; assert [x[2] for x in t] == [0, 0, 1, 1, 0] and all(x[:2] == [0, 0] for x in t); assert b.onto(4)[0][-1] == 0 == b.onto(4)[1][-1]
def test_modes_regular():
    setp(32003); b = F.V(**H.CASE, seed=6); assert [b.fam(c)[1] for c in range(5)] == [3 + (c in (2, 3)) for c in range(5)] and [b.fam(c)[2] for c in range(5)] == [0, 0, 1, 1, 0]
def test_differential():
    setp(32003); b = F.V(**H.CASE, seed=7); D = b.tens(2)[1]; assert not (D[0] @ D[1] % F.P).any() and not (D[1] @ D[2] % F.P).any()
def test_main_case():
    setp(32003); b = X.forced([(0, 0)], np.random.default_rng(77)); r = X.report(b); assert b.check() and r["by"] == [1, 0, 2, 2, 0] and r["h0"] == 0 and r["Y"] == dict(Qu=[1], Qd=[0], LN=[0], Le=[0]); assert b.onto(4) == ([16, 3, 3], [2, 0])
def test_ring_brings_twin():
    setp(101); b = F.V(**H.CASE, seed=66); assert [b.tens(c)[0][2] for c in range(5)] == [1, 1, 2, 2, 1]
def test_strengths():
    m = json.loads((R / "data/toe_pass13194_meet.json").read_text()); assert m["one Higgs pair, Q pair at top"]["best"][0] < .5 and m["all free"]["best"][0] < .1
