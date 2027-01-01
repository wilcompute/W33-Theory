import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13186_full as F
import toe_pass13186_shift as S
import toe_pass13189_label as B
import toe_pass13190_count as C
import toe_pass13190_family as Y
import toe_pass13190_settle as Q
J = lambda n: json.loads((R / "data" / f"toe_pass13190_{n}.json").read_text())
def test_parent_loop_number_is_zero():                                    # spin 1/2 number a/3 per index, a = 8, with one carrier and six spinless states
    assert abs(-11 / 3 + 8 / 3 + 1) < 1e-12
def test_indices():
    un = abs(np.exp(1j * F.ROOT @ S.T0) - 1) < .05; f, r = B.index(un & B.HH); assert np.allclose(f.sum(0), 3) and np.allclose(r.sum(0), 12) and np.allclose(r[un].sum(0), 3)   # three equal SU(3): complete set moves all strengths alike
    k = un & ~B.HH; assert k.sum() == 10 and abs(r[k].sum(0)[2]) < 1e-9 and abs(r[k].sum(0)[1] - 1) < 1e-9 and (C.TO[k].sum(1) > 0).all() and (C.TO[B.HH].sum() == 0)   # the heights touch these and only these
def test_tower_formula():                                                 # sum over copies against the closed form: difference of two phases
    n = np.arange(-400000, 400001); a, b = .13, .41; s = -np.log(abs(n + a) / abs(n + b)).sum(); assert abs(s - (C.lg(a) - C.lg(b))) < 1e-5
def test_recount_meets():
    b = J("best"); z = [x for x in b if x["M"] == 2e17 and abs(x["h"] - 1.6e16) < 1e13][0]; assert z["forces"] == 12 and z["light"] == [0, 0, 9] and z["miss2"] < .5 and z["neutrino"][0] < .05 < z["neutrino"][2]; assert min(x["miss1"] for x in b) > .5
def test_settle_slope():
    y = np.random.default_rng(0).normal(size=8); X = lambda v: np.array([v[0], v[1], -v[0] - v[1]]); f = lambda y: Q.V0(y[:6], X(y[6:]), 14)[0]; g = Q.V0(y[:6], X(y[6:]), 14); e = 1e-5; n = [(f(y + e * u) - f(y - e * u)) / 2 / e for u in np.eye(8)]; assert np.allclose(n, np.r_[g[1], g[2][0] - g[2][2], g[2][1] - g[2][2]], atol=1e-6)
    m = J("settle")["minimum"]; assert all(abs(v - .4) > .05 for v in m.values()) and not any(z["wanted"] for z in J("hold"))
def test_labels_threshold():
    L = {z["extra"]: z for z in J("family")["labels_kept"]}; assert L[.45]["merging"] > .4 and L[.55]["merging"] < 1e-4 and abs(L[0.]["energy"] - 13 / 162) < 1e-4 and abs(L[1.]["energy"] - 53 / 162) < 1e-4
def test_twist():
    assert not any(z["wanted"] for z in J("heights")) and len(J("heights")) == 21
