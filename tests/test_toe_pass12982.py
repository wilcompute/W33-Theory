"""Pass 12982: low-energy parity fit, EDM, geometry make-or-break, K12 group comparison."""
import json, os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data"); J = lambda n: json.load(open(os.path.join(D, f"toe_pass12982_{n}.json"), encoding="utf-8"))

def test_flavour_penalty():
    r = J("lowenergy"); assert abs(r["marginal"]["no parity, narrow"]["P"] / 5.38e-5 - 1) < .35 and all(1e-4 < v < 3e-2 for v in r["bayes_parity_vs_null"].values()) and len(r["bayes_parity_vs_null"]) == 2

def test_edm():
    e = J("lowenergy")["edm"]; k = "parity, masses + columns, wide | M ratio"; assert e[k]["below_present_limit"] < .05 and e[k]["median_number_of_light_D"] == 3
    m = e["parity, masses only, M/v' in 0.1..1e4 | M ratio"]; assert .4 < m["below_present_limit"] < .85 and m["median_number_of_light_D"] == 0

def test_geometry_dropped():
    g = J("geometry"); c = g["configurations"]; assert sum(c.values()) == 6048 and c["triangle"] == 4860 and g["flavour"]["triangle"]["nonzero_entries"] == 3 and all(v["best_P"] < .02 for v in g["flavour"].values())
    assert all(f["n_flat"] > 0 and max(f["yukawa_on_flat"]) < 1e-5 for f in g["flatness"])

def test_three_groups_of_order_648_differ():
    k = J("k12_leech"); assert k["norm 10"]["orbits"] == [60480] and k["stabiliser_of_norm10"] == 648
    a = [k[x]["element_orders"] for x in ("stabiliser_K12_norm10", "point_stabiliser_W33", "pair_stabiliser_P12978")]; assert all(sum(x.values()) == 648 for x in a) and a[0] != a[1] != a[2] != a[0]
