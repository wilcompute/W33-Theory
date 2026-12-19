"""Pass 12993: B-L odd source violates the theta limit; (B-L)^2 source fits; only s_u - s_d matters."""
import json, os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data"); J = lambda n: json.load(open(os.path.join(D, f"toe_pass12993_{n}.json"), encoding="utf-8"))

def test_square_of_b_minus_l(): assert abs((-2 / 3) ** 2 / (4 / 3) ** 2 - .25) < 1e-12
def test_odd_source_exceeds_limit(): k = J("kill"); assert k["light top partner only"]["over_limit"] > 3 and k["two lightest"]["over_limit"] > 100
def test_only_the_difference_matters():
    r = {x["rho"]: x for x in J("even")}; assert r[.25]["chi2"] < 1 and r[1.]["chi2"] > 100; d = [r[k]["s_u"] * (1 - k) for k in (-2., -.5, 0., .25)]; assert max(d) / min(d) < 1.08 and 5e-27 < r[.25]["dn"] < 1.8e-26
