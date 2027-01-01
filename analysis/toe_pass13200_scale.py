"""Pass 13200 I: one scale for the partners?  (1) two loop standard model running of the Higgs quartic, compared with the supersymmetric value (g2^2 + g'^2) cos^2(2 beta) / 8 : partner scale M_s without thresholds.
 (2) proton limit for class N: kappa x (two mixings .042 x .0086) against M_s and gaugino mass.  (3) charm from loops when only charm and up must come from loops.
 (4) one loop energy near the point where a pair gets mass g phi: sign of the force."""
import json
import numpy as np
from scipy.integrate import solve_ivp
import toe_pass13199_loops as O
import toe_pass13199_rate as R
L = 16 * np.pi ** 2
def rge(t, y):
    g1, g2, g3, h, l = y; b = np.array([41 / 10, -19 / 6, -7]); B = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]]); c = np.array([17 / 10, 3 / 2, 2]); g = np.array([g1, g2, g3]); dg = g ** 3 * (b / L + (B @ g ** 2 - c * h ** 2) / L ** 2); gp = .6 * g1 ** 2; a, q, s = gp, g2 ** 2, g3 ** 2
    dh = h * ((4.5 * h ** 2 - 17 / 12 * a - 9 / 4 * q - 8 * s) / L + (-12 * h ** 4 + 6 * l ** 2 - 12 * l * h ** 2 + h ** 2 * (131 / 16 * a + 225 / 16 * q + 36 * s) + 1187 / 216 * a ** 2 - 23 / 4 * q ** 2 - 108 * s ** 2 - 3 / 4 * a * q + 19 / 9 * a * s + 9 * q * s) / L ** 2)
    dl = (24 * l ** 2 - 6 * h ** 4 + 3 / 8 * (2 * q ** 2 + (q + a) ** 2) + l * (12 * h ** 2 - 9 * q - 3 * a)) / L + (-312 * l ** 3 - 144 * l ** 2 * h ** 2 - 3 * l * h ** 4 + 30 * h ** 6 + 80 * l * s * h ** 2 - 32 * s * h ** 4) / L ** 2; return [*dg, dh, dl]
def quartic(mt=172.5):
    y0 = [(5 / 3) ** .5 * .3583, .6478, 1.1666 - .00046 * (mt - 173.34), .9369 + .00556 * (mt - 173.34), .12604 + .00000 * mt]; s = solve_ivp(rge, (np.log(mt), np.log(1e16)), y0, rtol=1e-8, dense_output=True); assert s.success; return s.sol
def partner_scale(mt=172.5, tb=50, shift=0.):
    s = quartic(mt); m = np.logspace(3, 15, 4000); y = s(np.log(m)); c = ((1 - tb ** 2) / (1 + tb ** 2)) ** 2; d = y[4] - ((y[1] ** 2 + .6 * y[0] ** 2) / 8 * c + shift); k = np.nonzero(np.sign(d[1:]) != np.sign(d[:-1]))[0]; return float(m[k[0]]) if len(k) else None
MIX2 = .042 * .0086
def potential(x, ms2, lam=1.):
    """one loop energy of a pair with supersymmetric mass x and scalar soft mass ms2, in units lam"""
    f = lambda m2: m2 ** 2 * (np.log(np.maximum(m2, 1e-30) / lam ** 2) - 1.5); return (4 * f(x ** 2 + ms2) - 4 * f(x ** 2)) / 64 / np.pi ** 2
if __name__ == "__main__":
    o = dict(partner_scale={str((mt, tb, sh)): partner_scale(mt, tb, sh) for mt in (171.5, 172.5, 173.5) for tb in (50,) for sh in (-.01, 0, .01)}); o["proton"] = [dict(kappa=k, gaugino_TeV=g, scalar_one_heavy=float(R.need(k * .042, g * 1e3)), scalar_two_heavy=float(R.need(k * MIX2, g * 1e3))) for k in (1, .1, .01) for g in (1, 10)]; o["equal_masses_two_heavy"] = {str(k): float(R.need_eq(k * MIX2)) for k in (1, .1, .01)}
    ch = []
    for sp in (.5, 1., 1.5, 2., 2.5):
        z = O.sample(np.random.default_rng(1), 40000, .8, sp); ch.append(dict(spread=sp, median_charm=float(np.median(z[:, 0])), charm_within_3=float((abs(np.log10(z[:, 0] / .5)) < np.log10(3)).mean()), up_median=float(np.median(z[:, 1]))))
    o["charm"] = ch; x = np.array([.01, .05, .1, .2]); o["force"] = {str(s): potential(x, s).tolist() for s in (1e-5, -1e-5)}; print(json.dumps(o, indent=0).replace("\n", " ")); json.dump(o, open("../data/toe_pass13200_scale.json", "w"), indent=1)
