"""Pass 13186: all at once.  the turn aligns with the heights; heavy quark mass from its shift; numbers on the circle; one family field fails."""
import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13186_cubic as C
import toe_pass13186_full as F
import toe_pass13186_shift as S
J = lambda n: json.loads((R / "data" / f"toe_pass13186_{n}.json").read_text())
def test_touched():
    n = (F.W27[0] ** 2).sum(); assert F.TI.sum() == F.TJ.sum() == 10 and not F.TI[F.I] and not F.TI[F.Jx]; r = F.W27[F.I] - F.W27[F.Jx]; assert any(np.allclose(r, x) for x in F.ROOT); assert sum((abs(F.ROOT @ F.W27[F.I]) < 1e-9) & (abs(F.ROOT @ F.W27[F.Jx]) < 1e-9)) == 20
def test_slope_of_energy():
    e, sp = F.brane(1., 2.); t = np.random.default_rng(5).normal(size=6); g = [(F.V(t + 1e-5 * v, 12., 8., 1, e, sp)[0] - F.V(t - 1e-5 * v, 12., 8., 1, e, sp)[0]) / 2e-5 for v in np.eye(6)]; assert np.allclose(g, F.V(t, 12., 8., 1, e, sp)[1], rtol=1e-3, atol=1e-8)
def test_alignment():
    o = J("full"); assert all(z["forces_with_heights"] == 12 for z in o if z["cost"] > 0) and all(z["forces_with_heights"] == 8 for z in o if z["cost"] == 0); f = J("solve")["full"]; assert all(z["forces"] == 24 and z["forces_with_heights"] == 12 and z["light"] == 9 and z["light_touched"] == 3 for z in f)
def test_shift_against_full():
    e, sp = F.brane(.0045, 2.); o = S.minimize(F.V, S.T0, args=(12., 8., 1, e, sp), jac=True, method="BFGS", options=dict(gtol=1e-12)); p = F.W27 @ (o.x - S.T0) / 2 / np.pi; q, d, _ = S.phases(12, 8, 1, .0045, 2.); assert abs(p[S.TQ].mean() / q.mean() - 1) < .02 and abs(p[S.TD].mean() / p[S.TQ].mean() + 2) < 1e-4 and np.ptp(p[S.TQ]) < 1e-9
def test_three_quarters(): assert abs(J("solve")["ratio_without_push"] - .75) < 1e-3; a, b = (abs(S.phases(12, 8, 1, 1e-4, x)[0].mean()) for x in (.65, .85)); assert abs(a / b - 1) < .01
def test_sets():
    o = {z["sets"]: z for z in J("solve")["sets"]}
    for z in o.values():  # every window is unbroken: no point inside it misses
        for a, b, *_ in z["windows"]: assert all(m < .5 for l, m, _ in z["curve"] if a <= l <= b)
    w = [x[:2] for x in o[4]["windows"]]; assert any(.9 < a < 1.02 and 1.1 < b < 1.25 for a, b in w) and not any(a < .85 < b for a, b in w)
    assert o[2]["windows"] and all(b - a < 1e-4 and 5e7 < lo < hi < 2e8 for a, b, lo, hi in o[2]["windows"]) and all(b - a < .02 for a, b, *_ in o[3]["windows"]) and not o[1]["windows"]
def test_circle(): o = J("circle"); assert abs(o["copies_sum"] - o["exact"]) < 1e-4 and o["neutrino_step"]["0.667"][0] < o["seen"] < o["neutrino_step"]["0.667"][2] and o["proton_years"] > 1e39
def test_cubic():
    m = .2; S0 = C.hesse(m); g = np.einsum("abc,dbc->ad", S0, S0); assert np.allclose(g, g[0, 0] * np.eye(3)); o = J("cubic"); assert o["fit"]["chi2"][0] > 400 and (np.array(o["ten"]["0.1"]) > 1e-9).all()
    U = np.linalg.qr(np.random.default_rng(1).normal(size=(3, 3)))[0]; U *= np.linalg.det(U); r = np.random.default_rng(2).normal(size=(3, 3, 3)); r = sum(r.transpose(p) for p in C.itertools.permutations(range(3))); q = np.einsum("ai,bj,ck,ijk->abc", U, U, U, r); assert abs(C.I4(q, q, q, q) / C.I4(r, r, r, r) - 1) < 1e-9
