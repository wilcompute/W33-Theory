import json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
def test_no_internal_twister():
    import toe_pass13020_twist as T
    d = T.darg(); assert max(v for k, v in d.items() if not k.startswith("control")) < 1e-9 and min(v for k, v in d.items() if k.startswith("control")) > 1e-3
    s = T.sees(); assert s["weak"] < 1e-12 and s["other"] < 1e-12 and abs(s["along_BL"] - 1) < 1e-12
def test_cubic():
    import toe_pass13020_sym as S
    r = S.main(); assert r["on10"] == {1.0: 6, 0.0: 4} and r["on45"] == {2.0: 6, 1.0: 24, 0.0: 15} and r["sym10"] < 1e-12 and r["sym45"] < 1e-12 and r["overlap of eps_ijk a_k with symmetric matrices"] < 1e-12
def test_xu_flat(): o = json.load(open(os.path.join(ROOT, "research", "flavour_check", "xu_scan.json"))); t = {z["xu"]: z["total"] for z in o}; assert max(t[x] for x in (.5, .544, .62, .76)) - min(t.values()) < .5 and t[1.2] - min(t.values()) > 2
