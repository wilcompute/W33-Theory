import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13186_full as F
import toe_pass13189_label as B
import toe_pass13190_count as C
import toe_pass13190_twist as T
import toe_pass13191_clock as K
import toe_pass13191_full as A
J = lambda n: json.loads((R / "data" / f"toe_pass13191_{n}.json").read_text())
def test_two_planes_never_positive():
    r = np.random.default_rng(0).random((2000, 2))
    for a, b in r: assert abs(T.net((a, b, 0.), 1)[0] + 4 * (np.cos(np.pi * a) - np.cos(np.pi * b)) ** 2) < 1e-9
    assert max(T.net((a, b, 0.), -1)[0] for a, b in r) <= 1e-9 and all(abs(T.net((a, a, 0.), 1)).max() < 1e-9 for a, _ in r[:20])
def test_untouched_height_particles_are_complete():                       # equal shift for all three strengths: the free mass m0 drops out
    t = np.array(J("full")["turns"][3]["t"]); pr = F.ROOT @ t / 2 / np.pi; un = abs(pr - np.round(pr)) < .008; f, _ = B.index(un & B.HH); z = B.CL < 1e-9; assert z.sum(0).tolist() == [5, 5, 10]
    s = (f[:, None, :] * z[:, :, None]).sum((0, 1)); assert np.ptp(s) < 1e-9
def test_contact_mass_is_carrier_mass():                                   # once touched by height 1: g^2 9/7 (7/9)/2 h^2 = g^2 h^2 / 2
    assert abs(9 / 7 * 7 / 9 / 2 - .5) < 1e-12 and .389 in np.round(B.CL, 3)
def test_meets():
    q = [r for r in J("full")["rows"] if r["rule"] == "free" and r["miss"] < .5 and .025 < r["neutrino"] < .1]; assert len(q) > 20 and .8e16 < min(r["h"] for r in q) and max(r["h"] for r in q) < 2e16
    q = [r for r in J("full")["rows"] if r["rule"] == "loop" and r["u"] < .01 and r["miss"] < .5]; assert q and max(r["neutrino"] for r in q) < .01; assert J("full")["gravity_shift"] < .05
def test_clock():
    N = K.table((2, -2, 0), 1, 2, False); assert N.tolist() == [[0, 2, 1], [2, 4, 3], [1, 3, 2]]; assert J("clock")["fractions"][0] == "2/5" and not any(J("clock")["books"].values())
    m = J("mix"); assert m[0]["misfit"] < .45 and min(z["misfit"] for z in m if z["mixings"] and z["n"] == 5) > .7; assert J("seven")["predicted"]["Vus"][0] > .9
def test_folds():
    assert not any(z["turn"] in (18, 20, 24) for z in J("folds")) and len(J("folds")) == 646
