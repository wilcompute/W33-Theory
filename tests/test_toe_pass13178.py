import json, os, sys
D = os.path.join(os.path.dirname(__file__), "..", "data")
one = lambda n: json.load(open(os.path.join(D, "toe_pass13178_" + n + ".json")))

def test_walks_give_einstein():
    r = one("walk")["rows"]; v = {(x["space"], x["t"]): x["measured"] for x in r}; R = {x["space"]: x["R"] for x in r}; assert len(R) == 7
    for s in R: lim = 2 * v[s, .01] - v[s, .02]; assert abs(lim + R[s]) < .025 * max(R[s], 1), s

def test_grid_forgets_labels():
    a = one("grid")[0]["explained"]; L = [one("long_18_" + n) for n in ("4_30", "6_40", "8_50")]; assert a < .79 and L[0]["explained"] > .94 and min(x["explained"] for x in L[1:]) > .96 and all(1.4 < x["coefficient"] / x["predicted"] < 1.8 for x in L)
    assert one("long_14_8_12")["explained"] < .1 < one("long_14_8_40")["explained"]      # too few masses spoil long walks

def test_one_time():
    s = one("sign"); assert all(x["one_time"] == {"1": 50 if x["spread"] == 0 else 400} for x in s) and sum(x["draws"] for x in s[1:]) == 2400

def test_survival_rule():
    k = one("keep"); h = [x for x in k if x["cap"] == .5 and x["al"] > 0]; assert len(h) == 5 and all(x["left"] == [12] and x["hits"] == 16 and min(x["side"].values()) >= 7 for x in h)
    assert all(x["left"] == [15] for x in k if x["cap"] == 1 and x["al"] > 0) and all(x["left"] == [11] for x in k if x["cap"] < .4 and x["al"] > 0)

def test_bound_on_definiteness():
    import numpy as np
    r = np.random.default_rng(0)
    for _ in range(3000):
        X = r.normal(size=(3, 3, 3)) * np.exp(2 * r.normal(size=(3, 3, 3))) + 1j * r.normal(size=(3, 3, 3)); X /= np.linalg.norm(X); P = [np.linalg.norm(np.tensordot(X, X.conj(), (o, o))) ** 2 for o in ((1, 2), (0, 2), (0, 1))]; assert P[1] + P[2] <= 1 + P[0] + 1e-9

def test_equal_heights_and_partners():
    t = one("tension"); assert all(t[k]["chi2"] < 16 and t[k]["outside"] == ["bt"] for k in ("(0, 1)", "(1, 0)", "(1, 2)")) and t["(0, 2)"]["chi2"] > 35
    p = [x for x in one("partners")["rows"] if x["ratio"] == 16]; assert len(p) == 6 and min(x["MS_GeV"] for x in p) > 1.2e4 and all(x["tau"] > 2.4e35 for x in p if x["bidoublets"] == 1) and all(x["tau"] < 2.4e34 for x in p if x["bidoublets"] == 3)
