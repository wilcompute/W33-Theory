import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13197_quartic as Q
import toe_pass13198_light as L
import toe_pass13198_mix as M
import toe_pass13198_num as N
import toe_pass13198_sizes as Z
import toe_pass13198_sym as S
import toe_pass13198_texture as X
import toe_pass13198_wide as W
J = lambda n: json.loads((R / ("data/toe_pass13198_%s.json" % n)).read_text())
SAFE = {("A", (1, 3), (0, 2, 0, 0, 0)), ("c", (0, 0, 0, 1, 2))}; PAIR = {("A", (1, 3), (0, 2, 0, 0, 0)), ("c", (0, 2, 0, 0, 1))}
def test_safe_class():
    for s in (31, 32):
        r = X.build(1, SAFE, s); assert sum(r.dims(7)) == 0 and r.dims(3) == [3] * 5 and H.spectrum(r)["higgs"] == [0, 1, 0, 0, 1]; assert M.mix(r, 4, 1) == ([1, 0, 1, 1], 2); q = Q.study(r, 4, 1); assert q["QQQL"]["rank"] == q["uude"]["rank"] == 0
def test_paired_class():
    for s in (31, 32):
        r = X.build(1, PAIR, s); assert sum(r.dims(7)) == 0 and H.spectrum(r)["higgs"] == [0, 0, 1, 1, 0]; assert M.mix(r, 2, 2) == ([1, 0, 1, 1], 1); q = Q.study(r, 2, 2); assert q["QQQL"]["rank"] == 3 and q["uude"]["rank"] == 0
def test_forced_by_symmetry():
    r = S.build(0, 3, (0, 1, 1, 0, 1), 1, 0, 2, 99); assert S.judge(r)["higgs"] == [1, 0, 1, 1, 0] and [F.rank(v[:, :, 0]) for v in H.tables(r, 2, 2).values()] == [1, 0, 3, 2]
def test_laws():
    t = J("texture"); assert t["smooth"] > 5000 and all("[1, 0," in k for k in t["zero_neutrino"]); b = J("both"); assert b["aligned"] > 4000
    for k in b["kinds"]:
        sh, h, a, tab, q, u = eval(k)
        if q == u == 0: assert 0 in (tab[0], tab[2])
def test_numbers():
    o = Z.one(3, 1000); assert o["up"][0] > .4 and o["up"][1] < .4 * o["up"][0] and o["ckm"][0] > .9 and o["down"][0] > .6
def test_numeric_geometry():
    """field condition f g = 0, tangent frame, and the derivative of the splitting against a finite difference"""
    f, q = N.model(3, drop=Z.DROP["aligned"]); g = N.Geo(f, q, 200, 1); assert abs((g.fv * g.g).sum(1)).max() < 1e-10 and abs(np.einsum("nak,nk->na", g.e, q.d(g.z))).max() < 1e-9; z = g.z; a = np.random.default_rng(0).normal(size=5); e = 1e-6; x = f[1](z + e * a) - f[1](z - e * a); assert np.allclose(x / 2 / e, f[1].d(z) @ a, atol=1e-6)
def test_wide_and_light():
    assert [(x["space"], x["k"]) for x in W.scan() if x["divides"]] == [("quintic", 2), ("two cubics", 1)]; assert L.kappa(3e7, 1e3) > .1 > 1e-8 > L.kappa(1e4, 1e4, 50)
