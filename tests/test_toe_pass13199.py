import itertools, json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13197_higgs as H
import toe_pass13198_num as N
import toe_pass13198_sizes as Z
import toe_pass13198_texture as X
import toe_pass13199_law as W
import toe_pass13199_loops as O
import toe_pass13199_metric as T
import toe_pass13199_proton as P
import toe_pass13199_rate as B
import toe_pass13199_symm as S
J = lambda n: json.loads((R / ("data/toe_pass13199_%s.json" % n)).read_text())
def test_light_quarks_silent():
    for s in (41, 42): x = P.light(X.build(1, P.PAIR, s), 2, 2); assert (x["dimQ"], x["QQQ"], x["QQQ_one_heavy"], x["QQQ_light"], x["ueu"]) == (2, 3, 1, 0, 0)
def test_silence_is_not_automatic():
    """control: in other versions the coupling on massless quarks is not zero"""
    t = J("lightlaw"); assert t["QQQ_light_nonzero"] > 20 and t["ueu_light_nonzero"] > 50 and t["n"] > 2000
def test_symmetry():
    T_, TQ = S.allt(); rest = [t for t in T_ + TQ if t not in S.MISS]; assert S.explained(rest, S.MISS) == [False, False]; o = J("symm"); assert o["both"]["smooth"] == o["first only"]["smooth"] == 0 and o["second only"]["smooth"] == 1 and o["control"]["paired_class_smooth"]
    h = S.hnf([[2, 0, 0, 0, 0, 0, 0, 0], [0, 3, 0, 0, 0, 0, 0, 0]]); assert S.inside(h, [4, 3, 0, 0, 0, 0, 0, 0]) and not S.inside(h, [1, 0, 0, 0, 0, 0, 0, 0]) and not S.inside(h, [0, 0, 1, 0, 0, 0, 0, 0])
def test_support_bound():
    q = W.charges(1, 2, 2); assert sorted(W.uncovered(q["L"], q["N"], 4)) == [(0, 0, 0, 0, 6), (0, 0, 4, 2, 0), (0, 0, 5, 0, 1), (0, 5, 0, 0, 1)]
def test_loop_integral():
    a, b, c = .7, 1.9, 1.3; k = np.linspace(0, 1, 200001)[1:-1]; u = k / (1 - k); v = u / ((u + a) * (u + b) * (u + c)) / (1 - k) ** 2; assert abs(v.sum() * (k[1] - k[0]) - O.I(*map(np.array, (a, b, c)))) < 1e-4
    z = O.sample(np.random.default_rng(0), 200, 0., .5); assert z[:, [0, 2, 4]].max() < 1e-12
def test_rate(): assert abs(B.need(.042, 1e3) / B.need(1, 1e3) - .042 ** .5) < 1e-9
def geo(n=900): f, Q = N.model(12, drop=Z.DROP["aligned"]); return f, Q, T.make(f, Q, n, 3)
def test_metric_derivatives():
    """analytic derivative of the traceless field strength against a finite difference, and the count of sections (80 + 2 for the Higgs pair)"""
    f, Q, g = geo(60); T.put_space(g); g.E0 = g.E; big = T.make(f, Q, 400, 4); big.E0 = big.E; hy = T.HYM(big, 3); assert hy.n == 82; B_, D = hy.ev(g); r = np.random.default_rng(1); x = r.normal(size=hy.B.n); d = hy.B.mat(x, hy.n); e = 1e-5; G = hy.G; L, LB, LU, K, K0 = hy.curv(B_, D, G); dK = (hy.curv(B_, D, G + e * d.T)[3] - hy.curv(B_, D, G - e * d.T)[3]) / 2 / e
    jb = hy.jac(LB[:, None], None) @ x; an = hy.jac(LU, None) @ x - .5 * (jb @ K + K @ jb); ev = lambda K: np.stack([np.trace(K, axis1=1, axis2=2), np.trace(K @ K, axis1=1, axis2=2)]); assert np.allclose(np.trace(an, axis1=1, axis2=2), np.trace(dK, axis1=1, axis2=2), atol=1e-4)
def test_volume_fit():
    f, Q, g = geo(1500); cy = T.CY(3); e = cy.fit(g, 4); assert e[0] > .25 and e[-1] < .1; T.put_space(g, cy); assert np.allclose(abs(np.linalg.det(np.concatenate([g.z[:, None], (Q.d(g.z).conj() / np.linalg.norm(Q.d(g.z), axis=1)[:, None])[:, None], g.e], 1))), 1)
def test_sizes_stable():
    x = J("sizes")["runs"]; a = np.array([[r["level_0"]["up"], r["level_2"]["up"]] for r in x]); assert len(a) >= 10 and abs(np.median(a[:, 1]) / np.median(a[:, 0]) - 1) < .3 and max(r["volume_after"] for r in x) < .08
