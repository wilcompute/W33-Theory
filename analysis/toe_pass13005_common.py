"""Pass 13005: published inputs at v' (Pass 13004) and the NuFIT 7.0 delta_CP profile (normal ordering, read from Fig. 1 of arXiv:2612.27390; solid = without, dashed = with Super-K tables; reading error about 0.3)."""
import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13001_threshold as H
_F = (math.log10(float(os.environ.get('TOE_VP', 9e10))) - 9) / 3; _ip = lambda a, b: math.exp(math.log(a) * (1 - _F) + math.log(b) * _F); Y = dict(u=_ip(3.90e-6, 3.37e-6), d=_ip(.87e-5, .75e-5), s=_ip(1.72e-4, 1.50e-4), c=_ip(1.98e-3, 1.71e-3), b=_ip(.844e-2, .719e-2), t=_ip(.5838, .5138), e=_ip(2.8508e-6, 2.7978e-6), m=_ip(6.0056e-4, 5.8939e-4), l=_ip(1.0201e-2, 1.0012e-2))
H.MR[:] = [Y["c"] / Y["u"], Y["t"] / Y["c"], Y["s"] / Y["d"], Y["b"] / Y["s"]]; H.LEP = (Y["m"] / Y["e"], Y["l"] / Y["m"]); H.GBL = .31; H.L.YT, H.L.YB, H.L.YTAU = Y["t"], Y["b"], Y["l"]
DX = np.array([0, 10, 20, 30, 45, 60, 75, 85, 100, 120, 140, 160, 180, 190, 207, 220, 240, 260, 280, 290, 310, 327, 340, 350, 360.]); DS = np.array([5.0, 5.5, 5.9, 7.0, 8.9, 10.6, 11.7, 11.9, 11.3, 8.3, 4.2, 1.5, .3, .3, 0, .5, 1.8, 3.0, 3.7, 3.75, 3.4, 3.0, 3.4, 4.1, 5.0]); DD = np.array([8., 9.3, 10.1, 11.6, 13.6, 15.1, 15.9, 15.7, 14.6, 10.6, 5.5, 1.9, .4, .2, .1, .1, .9, 2., 2.8, 3., 3.15, 3.6, 4.8, 6.4, 8.])
def ddelta(d, tables=False): return float(np.interp(d % 360, DX, DD if tables else DS))
def flux(v, sg): return np.r_[v, sg * math.acos(-v[2] * math.tan(v[0]) * math.tan(v[1]))]
def base(i): return np.array(json.load(open(os.path.join(ROOT, "data", f"toe_pass13004_published_{i}.json")))["flux"]["x"]), np.sign(H.start(i)[0][15]), H.start(i)[1]
