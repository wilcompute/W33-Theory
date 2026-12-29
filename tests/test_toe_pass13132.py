"""Pass 13132: quick checks."""
import json, pathlib, sys
import numpy as np
ROOT = pathlib.Path(__file__).parents[1]; sys.path.insert(0, str(ROOT / "analysis"))


def data(n): return json.load(open(ROOT / f"data/toe_pass13132_{n}.json"))


def test_order_exact_and_copies():
    from toe_pass13132_order import theorem, one
    assert theorem(150); a, b = one(3, 300, .5, 1, 0), one(3, 300, .5, 100, 0); assert b["right"] > .95 > a["right"] and b["false"] < a["false"] and b["backwards"] == 0


def test_strip_levels_off():
    m = np.mean([[x["S"] for x in r["rows"] if x["l"] in (.3, .4, .5)] for r in data("strip_4_6000_0")], 0); w = np.mean([[x["waves"] for x in r["rows"] if x["l"] in (.4, .5)] for r in data("strip_4_6000_0")], 0); assert abs(m[2] / m[1] - 1) < .05 and w[1] / w[0] > 1.5


def test_exact_strip_is_flat():
    from toe_pass13132_exact import strip
    assert abs(strip(4, .3, .1) / strip(4, .5, .1) - 1) < .02


def test_room():
    from toe_pass13132_uneven import room
    r, up = room(); assert up and abs(r[-1]["value"] - 1) < 1e-12 and abs(r[0]["value"] - 1 / 3) < 1e-12


def test_square_world_is_the_old_one():
    import toe_pass13132_uneven as U
    r = U.one.__globals__["np"]; assert r is np; q = data("uneven")["worlds"]; t = lambda a: np.mean([(np.argmax(np.array(w["history"])[:, 2] > .5) + 1) * 1200 for w in q if w["high"] == a]); assert t(40) < t(10) < t(4) < t(2) and t(2) > 3 * t(40)


def test_unseen():
    from toe_pass13132_unseen import census, V
    c = census(6, V); assert c.sum() == 5**6 and sum(c[m] for m in range(16) if m & 9 == 9) == c[15] == 6
    R = data("unseen")["worlds"]; assert all(min(r["top"].values()) > .9 for r in R if r["met"] == ["I", "AB"]); assert all(max(r["top"]["B"], r["top"]["AB"]) < .1 for r in R if r["met"] == ["I", "A"])


def test_dice():
    G = [r["layers"] for r in data("dice") if r["eps"] == .1]; assert sum(None not in q for q in G) == 12; d = [x[1] - x[2] for q in G for x in q if x]; assert abs(np.mean(d)) < .1 and np.sqrt(np.mean(np.square(d))) < .3
