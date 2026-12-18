"""Pass 12983: anomaly selection under parity, texture probability, EDM, leptons."""
import itertools, json, os
from fractions import Fraction as F
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data"); J = lambda n: json.load(open(os.path.join(D, f"toe_pass12983_{n}.json"), encoding="utf-8"))

def test_anomaly_selection_by_hand():
    """SU3^2 F = 2 sum(q + q') with q' the charge of Q^c: zero for q' = -q; 4 sum(q) for q' = +q, so three distinct non-negative charges are impossible"""
    t = J("selection")["anomalies"]; assert t["inverting"]["anomaly_free_with_three_distinct_usable_quark_charges"] == 0 and t["commuting"]["anomaly_free_with_three_distinct_usable_quark_charges"] == 756
    assert all(sum(q) for q in itertools.product(range(4), repeat=3) if len(set(q)) == 3); q = (F(4, 3), F(1, 3), F(-5, 3)); assert sum(q) == 0 and (q[0] - q[1], q[1] - q[2]) == (1, 2)

def test_texture():
    b = J("selection")["bayes"]; assert b["inverting_vs_null"] < 2e-3 and .1 < b["commuting_continuous_vs_null"] < .35 and .25 < b["commuting_320_vs_null"] < .55 and b["commuting_averaged_vs_null"] > .03
    assert abs(b["mixed_masses_vs_null"] / b["commuting_320_vs_null"] - 1) < .4

def test_edm_allowed():
    e = J("edm_rival")["edm"]; assert e["charges (3,2,0) | two-loop"]["allowed"] > .97 and 5e-29 < e["charges (3,2,0) | two-loop"]["percentiles"][2] < 1e-27 and e["charges (3,2,0) | two-loop"]["above_1em28"] > .5

def test_leptons_need_other_charges():
    l = J("leptons"); assert l["(1, 0, 0)"]["P_mixing"] > 100 * l["(3, 2, 0)"]["P_mixing"]
