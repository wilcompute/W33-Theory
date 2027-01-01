import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13198_texture as X
import toe_pass13199_proton as P
import toe_pass13199_symm as S
import toe_pass13200_arrow as W
import toe_pass13200_class as C
import toe_pass13200_limit as K
import toe_pass13200_parity as A
import toe_pass13200_scale as I
import toe_pass13200_slope as Z
J = lambda n: json.loads((R / ("data/toe_pass13200_%s.json" % n)).read_text())
def test_paired_class_keeps_quark_number():
    x = A.study(X.build(1, P.PAIR, 5), 2, 2); assert x["Nudd"]["all"] == x["uude"]["all"] == 0 and x["NQLd"]["all"] == x["QQQL"]["all"] == 3 and x["NQLd"]["light"] == x["QQQL"]["light"] == 0
def test_not_automatic():
    s = J("why")["summary"]; assert s["Nudd"]["nonzero"] > 400 and s["QQQL"]["nonzero_on_light_with_quark_tables"] == 0; t = J("two"); assert len(t["ok"]) > 200 and min(x["QQQ_one_heavy"] for x in t["ok"]) > 0
def test_new_class():
    """a seed that was not used before"""
    x = C.exact(47); assert x["smooth"] and x["families"] == [3] * 5 and x["higgs"] == [0, 1, 0, 0, 1] and x["stable"] == (5, 20, 20) and x["tables"] == [1, 0, 3, 3]; assert x["couplings"] == dict(NQLd=0, Nudd=0, NLLe=0, QQQL=2, uude=0) and x["QQQL_by_heavy"] == dict(none=0, one=[0, 0], two=2)
def test_unique_start(): n = J("near"); assert n["n"] == 2445 and len(n["S"]) == 1
def test_small_number_scales_light_masses():
    def t(e): C_, Q = Z.coefs(5); [C_.__setitem__(k, 0) for k in C.FIVE]; C_[C.SMALL] *= e; return Z.tables(C_, Q)
    a, b = t(1e-3), t(1e-4); s = lambda x, k: np.array(x[k]) / x[k][0]
    for k in ("down", "lepton"): assert np.allclose(s(a, k)[1:] / s(b, k)[1:], 10, rtol=.1)
    assert max(a["neutrino"]) < 1e-9 and max(s(a, "up")[1:]) < 1e-9
def test_price_of_the_second_number():
    x = K.look([C.SECOND], 48); assert x["coloured_pairs"] == 1 and x["doublet_pairs"] == 1 and x["smooth"]; assert K.look([], 48)["coloured_pairs"] == 0
def test_no_phase_symmetry():
    T_, TQ = S.allt(); assert not any(S.explained([t for t in T_ + TQ if t not in C.FIVE], C.FIVE))
def test_sizes():
    d = J("sizes"); a, b = d["one"]["summary"], d["two"]["summary"]; assert a["n"] == b["n"] == 20 and b["worst"] < a["worst"] < 5 and a["after"]["e_tau"] > 10 and b["after"]["e_tau"] > 3
def test_memory_ring():
    h, e = W.walk(0, 600); g, e1 = W.walk(5, 600); assert max(e, e1) < 1e-10 and h[1:, 1].max() > .9 and g[1:, 1].max() < .2
    o = J("arrow"); assert o[10]["best_return"] < .1 < o[2]["best_return"]
def test_force_sign():
    x = np.array([.05, .1]); p, m = I.potential(x, 1e-5), I.potential(x, -1e-5); assert p[1] < p[0] < 0 < m[0] < m[1]
    assert 3e3 < I.partner_scale() < 8e4
