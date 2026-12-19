"""Pass 13002, part 1.  Identity: the flux rule cos t = -r is a right angle at point 2 when the phases of 1 and 3 are aligned along their own link <1|3> > 0.
 e1, e3 = unit parts of w1, w3 orthogonal to w2;  x = <e1|e3> exp(-i arg<1|3>);  c = Re x.   Energy of the parallel track (CP2_TREES.md): E = -sqrt(1+c) - sqrt(1-c), least at c = 0.
 Compare sensitivity to a pair term eps |<1|3>|^2 with the oscillator model E = -|o12 o23|^2 sin^2 Phi (FLUX_MEDIATOR.md) and the four-dimensional loop."""
import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass12997_loops as L
out = {}; t = np.linspace(0, math.pi, 36001)
def geo(x, t, frame):
    W = L.points(x, t); w1, w2, w3 = W.T; o = lambda a, b: np.vdot(a, b); e1 = w1 - w2 * o(w2, w1); e3 = w3 - w2 * o(w2, w3); e1, e3 = e1 / np.linalg.norm(e1), e3 / np.linalg.norm(e3); z = o(e1, e3)
    ph = o(w1, w3) if frame == 13 else o(w1, w2) * o(w2, w3); return (z * np.exp(-1j * np.angle(ph))).real, abs(o(w1, w3)) ** 2, np.angle(o(w1, w2) * o(w2, w3) * o(w3, w1)), abs(o(w1, w2) * o(w2, w3)) ** 2
for i in (12, 3):
    x = json.load(open(os.path.join(ROOT, "data", f"toe_pass13001_threshold_{i}_0.6.json")))["split_c2_flux"]["x"]; r = x[2] * math.tan(x[0]) * math.tan(x[1]); tt = t[::40]; g = np.array([geo(x, a, 13) for a in tt]); h = np.array([geo(x, a, 2)[0] for a in tt]); c, D, Ph, AB = g.T; fine = lambda E: float(np.degrees(tt[np.argmin(E)]))
    T = lambda c: -np.sqrt(1 + c) - np.sqrt(1 - c); loop = lambda c: -sum((1 + s * c) ** 2 * (np.log(1 + s * c) - 3) for s in (1, -1)) / 8; osc = -AB * np.sin(Ph) ** 2
    rule = math.degrees(math.acos(-r)); d = dict(rule=rule, zero_of_c=float(np.degrees(np.interp(0, -c, tt))), tangent_13=fine(T(c)), tangent_2=fine(T(h)), loop_13=fine(loop(c)), shift={})
    for e in (0, .003, .01, .03, .1): d["shift"][e] = dict(tangent=fine(T(c) + e * D) - rule, loop=fine(loop(c) + e * D) - rule, oscillator=fine(osc + e * D) - rule)
    d["gain"] = dict(tangent=float(np.ptp(T(c))), oscillator=float(np.ptp(osc))); out[i] = d; print(i, {k: (round(v, 3) if not isinstance(v, dict) else v) for k, v in d.items() if k != "shift"}); [print("   pair term", e, {k: round(v, 2) for k, v in s.items()}) for e, s in d["shift"].items()]
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13002_tangent.json"), "w"), indent=1)
