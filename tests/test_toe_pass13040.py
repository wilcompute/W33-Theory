"""Pass 13040: fixed mix excluded, exact selection ratio, Green-Schwarz scan, source response."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13040():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13040.json")))
    k = d["k_eff"]; assert abs(k["plain"][0] + 1.9533) < 1e-3 and abs(k["odd"][0] + 6.4641) < 1e-3 and k["pull"] > 10
    m = d["multiplicity"]; assert m["residual"] < 1e-10 and abs(abs(m["c_pure_plus3"][1]) - 90) < 1e-6
    gs = d["green_schwarz"]; assert gs["minimal_model"][0]["b"] == []
    good = {(s["n10"], s["n16"], s["n45"], s["n54"]) for s in gs["with_integer_b"]}
    assert (3, 7, 3, 0) in good and (6, 8, 2, 0) in good
    r = d["source_response"]; assert r["half period (1/2,0)"]["dG_dIm_tau"] > 0.05 and abs(r["fixed points (2/3,1/3)"]["dG_dIm_tau"]) < 1e-4  # lattice-sum truncation ~1e-5
