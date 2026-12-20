import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass13019_{n}.json")))
def test_light():
    import toe_pass13019_light as L
    o = L.numbers(3e5); assert 1e-13 < o["frac_at_kd"] < 1e-11 and 3e-18 < o["B0_gauss"] < 3e-17 and abs(o["h_over_s"] * o["alpha_Y_inv"]**-1 / (2 * math.pi) / 8.2e-10 - 1) < 1e-9
def test_proton_softer(): t = load("thresholds"); h = [t[s]["HK_A"] for s in ("0.0", "0.5", "1.0", "2.0")]; assert h == sorted(h, reverse=True) and .6 < h[0] < .8 and h[2] < .35 and t["1.0"]["noDM"]["HK"] < .12
def test_theta_bounds(): b = load("more")["theta"]; assert b["one_gauge"] < 5e-11 and b["two_gauge"] < 1e-12 and b["one_segment_relative"] < 1e-15
def test_e8_branching(): assert load("more")["e8"] == {"45": 40, "10x6": 60, "SU4": 12, "(16,4)": 64, "(16bar,4bar)": 64}
