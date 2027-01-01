"""Pass 13187 C: ripples from a second field.  first field: fast roll from a top with curvature eta (V''/V MP^2 = eta < 0), x = phi/MP grows as exp(s N), s = (-3 + sqrt(9 - 12 eta))/2, growth ends at x = 1.
 its own ripples zeta1 = H/(2 pi MP s x) must stay below a tenth of the seen 4.6e-5 during the seen window (8 powers of e); the rate must be constant enough: epsilon = s^2 x^2 / 2 < .02.
 how many powers of e fit between those two ends?  -> largest H.  then second field sigma (angle of range f, mass^2 = c H^2): zeta = (2/3) r H/(2 pi f theta), local non-gaussianity 5/(4 r), tilt = -2 eps + 2 c/3."""
import json
import numpy as np
MP = 2.435e18; Z = 2.1e-9 ** .5; C = json.load(open(__file__.replace("analysis", "data").replace("toe_pass13187_second.py", "toe_pass13185_grow.json"))); s = lambda e: (-3 + np.sqrt(9 - 12 * e)) / 2
def room(e, H, red=.1): lo = H / 2 / np.pi / MP / s(e) / (red * Z); hi = np.sqrt(2 * .02) / s(e); return float(np.log(hi / lo) / s(e))
def largest(e, N=8.): hi = np.sqrt(.04) / s(e); return float(hi * np.exp(-N * s(e)) * 2 * np.pi * MP * s(e) * .1 * Z)
def window(e, H):                                                        # powers of e after the seen window until the end of this growth
    return float(np.log(1 / (np.sqrt(.04) / s(e))) / s(e))
if __name__ == "__main__":
    e, H = C["eta"], C["H_GeV"]; o = dict(eta=e, growth=float(s(e)), H_circle=H, room_at_circle=room(e, H), largest_H_for_8=largest(e), after_window=window(e, H), table={str(x): dict(growth=float(s(-x)), largest_H=largest(-x)) for x in (.05, .1, .2, .5, 1.26, 2.)}, second={})
    for h in (1e9, 1e10, 1e11, 1e12, largest(e)):
        o["second"]["%.1e" % h] = {"r=%g" % r: dict(field_value=float(2 / 3 * r * h / 2 / np.pi / Z), local_shape=5 / 4 / r - 5 / 3 - 5 * r / 6) for r in (.1, .3, 1.)}
    o["needed_total"] = {"%.0e" % h: float(61 + .5 * np.log(h / 1e14)) for h in (1e8, 1e10, 1e12)}; o["needed_curvature"] = -3 / 2 * .035; f = 1.2e16; o["natural_mass2_over_H2_of_phase"] = {"%.0e" % m: float((m / largest(e)) ** 2) for m in (1e8, 1e9, 1e10)}; print(json.dumps(o, indent=0)); json.dump(o, open("../data/toe_pass13187_second.json", "w"), indent=1)
