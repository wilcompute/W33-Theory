import json, sys
from pathlib import Path

import numpy as np

A = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "analysis"))
D = lambda n: json.loads((A / f"data/toe_pass13129_{n}.json").read_text())


def test_two_rulers():
    from toe_pass13129_join import bridge, exact, frame
    ok, S = exact(); assert bridge() == 0 and ok and frame() == ("1", "0") and all(max(S[k]) < 1e-9 for k in ("cosh", "sinh", "exp")) and all(max(S[k]) > 1e-3 for k in ("plain", "quadratic", "wrong_strength"))


def test_changes_only():
    from toe_pass13129_shift import shell
    q = shell((0, 300, (15,), (.4,), 1e-3))[0]; assert abs(q["dS_changes_only"] / q["energy"] - 2 / 3) < .02
    q = shell((1, 300, (15,), (.4,), 1e-3))[0]; assert abs(q["dS_changes_only"] / q["energy"] - 2) < .06


def test_moment_rule():
    Ns = (300, 600, 1200, 2400); f = lambda d, q, l: [np.mean([x["S"] for r in D("witness") if (r["d"], r["N"]) == (d, n) for x in r["rows"] if (x["rule"], x["l"]) == (q, l)]) for n in Ns]
    for l in (.5, .7):
        assert .12 < np.polyfit(np.log(Ns), f(2, "moment", l), 1)[0] < .2 and .28 < np.polyfit(np.log(Ns), np.log(f(3, "moment", l)), 1)[0] < .45 and np.polyfit(np.log(Ns), np.log(f(3, "cv", l)), 1)[0] > .85


def test_layers_fresh():
    from toe_pass13127_confirm import events
    from toe_pass13129_witness import layers
    X = events(2, 400, np.random.default_rng(1)); h = layers(X); D = X[None] - X[:, None]; C = (D[..., 0] > 0) & (D[..., 0]**2 >= D[..., 1]**2); P = C.astype(float); k = 1
    while P.any(): P = ((P @ C) > 0).astype(float); k += 1
    assert h.max() == k


def test_distance():
    f = lambda k, e, c, n: [r["history"][-1][0] for r in D("distance") if (r["kind"], r["errors"], r["clamp"], r["contact"]) == (k, e, c, n)]
    assert min(f("raid", 1e-6, False, 16)) > .9 and max(f("raid", 1e-6, True, 16)) == 0 and min(f("dice", 1e-5, False, 16)) > .8 and max(f("found", 1e-5, False, 1)) < .15


def test_distance_fresh():
    from toe_pass13129_distance import one
    assert one(("found", .003, 1e-5, False, 16, 9))["history"][-1][0] > .7


def test_careless_learn():
    f = lambda m, sym: [np.mean([h[3] for h in r["history"][-20:]]) for r in D("rate") if (r["world"], r["start"], r["symbol"], r["blocks"]) == ("task", m, sym, 60)]
    assert min(f(0, 6)) > .8 and len(f(0, 6)) == 12 and max(f(7, 6)) < .05 and min(f(7, 8)) > .5
