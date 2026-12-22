import json, math, os, sys
R = os.path.join(os.path.dirname(__file__), ".."); sys.path[:0] = [os.path.join(R, "analysis"), os.path.join(R, "papers", "toe")]
import toe_pass13094 as P
def test_no_antisymmetric_with_massive_leptons():
    w = P.wilson(); assert sum(w.values()) == 243 and w["antisymmetric | zero"] == 54 and all(k == "antisymmetric | zero" or not k.startswith("anti") for k in w)
def test_links_and_steps():
    l = json.load(open(os.path.join(R, "data", "toe_pass13094.json")))["links"]; assert l["best"][0][0] > .15 and l["random_better"] > .5 and l["rank_range_a3"][1] < 36 < math.pi * math.sqrt(26 * 29) / 2
    s = {o["name"]: o["chi2"] for o in json.load(open(os.path.join(R, "research", "flavour_check", "modular_step.json")))}; assert s["Delta(i)"] > 7 > s["q(i) = exp(-2 pi)"]
def test_ledger():
    import build; assert build.check() == []
def test_partner_masses_drop_out():
    import toe_pass13094_plane as L; assert all(L.F(x) == 0 for x in (L.down, L.bidoublet, L.up)) and L.scale()[2] > 1.22e19
