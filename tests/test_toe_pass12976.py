"""Pass 12976: colour-centre orbifold, E8 family, Higgs Parity threshold, flavour under parity."""
import json, math, os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
J = lambda n: json.load(open(os.path.join(D, f"toe_pass12976_{n}.json"), encoding="utf-8"))

def test_colour_centre_splits_family():
    o = J("colour_centre_orbifold"); fam = o["family"]; z = o["zero_modes_16"]; key = lambda f: str(tuple(f))
    assert z[key(fam["16_Q"])] == {"LH": {"Q": 6}, "RH": {}} and z[key(fam["16_Qc"])] == {"LH": {"Qc": 6}, "RH": {}}
    assert z[key(fam["16_L"])] == {"LH": {"L": 2, "Lc": 2}, "RH": {}} and o["gauge_zero_modes"] == {"A_mu": 15, "A_z": 0}
    # left-right symmetry: (D-parity: P -> P^-1) x (rotation by pi: fixed points 1 <-> 2) exchanges 16_Q and 16_Qc and fixes 16_L
    sw = lambda f: [f[0], f[2], f[1]]
    assert sw(fam["16_Q"]) == fam["16_Qc"] and sw(fam["16_L"]) == fam["16_L"]
    assert len(o["order3_census"]) == 6 and [k for k, v in o["order3_census"].items() if v == [[4, 6, 6]]] == ["A1 A1 A2 U1^1"]

def test_local_gauge_anomalies_need_one_chirality():
    o = J("colour_centre_orbifold")["localised"]
    for chi, r in o.items():
        bad = any(not k.startswith("q") for x in r for k in x); same = chi in ("(1, 1, 1)", "(-1, -1, -1)"); assert bad != same
    assert J("colour_centre_orbifold")["box"] == {"16": [-1.0, .75], "10": [1.0, -0.0], "45": [2.0, 3.0], "54": [18.0, 3.0]}

def test_one_e8_adjoint_is_one_family():
    e = J("e8_family"); assert sum(r["count"] for r in e["scan"]) == 3 ** 8
    assert sorted(e["zero_mode_content"].values()) == [9, 9, 9] and e["cubic"]["triples"] == 27 and e["cubic"]["within_fewer_than_three_blocks"] == 0
    assert e["max_3B_in_248"] == 2

def test_threshold():
    t = J("threshold"); f54 = lambda r: r ** 4 - math.log(r * r) + (r ** 6 - r ** 4 / 2) * math.log(1 - 1 / r ** 2)
    assert abs(t["cases"]["54 r=1.50"]["f"] - f54(1.5)) < 1e-9
    m = [c["Mt"] for c in t["cases"].values()]; assert max(m) < 172.95 and abs(t["no_threshold"]["Mt"] - 172.44) < .02 and .35 < t["budget"]["sigma"] < .45
    assert all(abs(o["Mt"] - 172.88) < .02 for o in t["orbifold"].values())
    p = t["perturbativity"]; assert p["kappa=1/3 up X (u,c,t) = ('54', '54', '54')"]["alpha_U"] is None and p["kappa=1/3 up X (u,c,t) = ('45', '45', '45')"]["alpha_U"] < .12

def test_flavour_and_ledger():
    f = J("flavour_ledger"); assert .15 < f["textbook FN (Q,U,D free)"]["P"] < .25 and f["parity, family charges + heavy masses"]["P"] < .005
    lo, hi = f["ledger"]["evidence"]; assert .01 < lo < hi < .03
