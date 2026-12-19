"""Pass 12991: one isospin-odd local coupling fits quark mixing; running alone does not."""
import json, os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data"); J = lambda n: json.load(open(os.path.join(D, f"toe_pass12991_{n}.json"), encoding="utf-8"))

def test_isospin_fits_and_rivals_fail():
    r = J("isospin"); a = r["isospin s_u = -s_d"]; assert a["chi2"] < 4 and .01 < abs(a["s"]) < .03 and all(v["chi2"] > 10 for k, v in r.items() if not k.startswith("isospin")); assert 1e-27 < a["dn"] < 1e-26
def test_running_alone_fails(): assert all(x["chi2"] > 300 for x in J("loops")["scan"])
