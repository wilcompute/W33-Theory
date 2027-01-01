import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13194_four as F
import toe_pass13195_couple as C
import toe_pass13195_final as T
import toe_pass13196_hidden as N
import toe_pass13196_low as L
import toe_pass13196_massey as M
import toe_pass13196_susy as S
def test_hidden_bundle():
    F.P = N.P = 32003; r = N.spectrum(6); assert r["complex_ok"] and r["h0"] == [0] * 5 and sum(r["h1"]) == 14 and [w[0] for w in r["wedge2"]] == [1, 0, 0, 0, 0]
def test_band_maps_full_rank():
    f, n = N.maps(6); r = np.random.default_rng(0)
    for pt in ([1, 0, 0, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 1], [0, 1, 0, 0, 0], *r.normal(size=(5, 5)).tolist()): assert np.linalg.matrix_rank(np.array([[sum(v * np.prod(np.array(pt) ** np.array(m)) for m, v in e.items()) for e in row] for row in f])) == 6
def test_main_case():
    F.P = 32003; b = T.make("S", 21); s = b.spec(); assert b.check() and [s[k] for k in ("Q", "u", "e", "Qb", "ub", "eb")] == [3, 4, 3, 0, 1, 0] and s["trip"]["five"] == 0 and s["doub"]["five"] == 1 == s["doub"]["coupled"]; assert T.stable(b) == dict(V=0, Vdual=0, two=0, three=0) and [F.rank(y) for y in C.up(b)] == [1]
def test_couplings_zero_and_control():
    F.P = 10007; b = T.make("S", 22); d = C.down(b)[0]; m = M.triple(b)[0]; assert d["span_udd"] == d["span_QdL"] == d["span_eLL"] == 0 and m["QQQL"] == m["uude"] == 0 and m["closed"]; a = M.triple(T.make("A", 1))[0]; assert a["uude"] == 1 and a["closed"]
def test_heights():
    assert L.need("ten", "five", "Hd") == 0 and L.need("ten", "five", "five") == 1 and L.need("ten", "ten", "Hu") == 0
def test_susy_scale():
    assert 1e4 < S.m(2e16, 25, 0, 27) < 1e5
def test_record():
    d = json.loads((R / "data/toe_pass13196_main.json").read_text()); assert len(d["check"]) == 6 and all(x["third"]["up"] == [1] and x["fourth"]["QQQL"] == 0 for x in d["check"])
