"""Pass 13198 I: estimates for the aligned class.  (1) light families from loops that carry the heavy mass: m = c alpha m_heavy (mixing)^2, c = 2/(3 pi) for the strong force, 1/(2 pi) 3/5-normalised for hypercharge, loop function f = 1/3; left right mixing of the partners 1 (up) or tan beta (down, lepton).
 (2) proton: fourth order coupling kappa / M with M = 1.2e16; usual bound kappa/M_P < 1e-7 for partners and gauginos at 1 TeV, scaling (m_gaugino / m_scalar^2), worse like (tan beta / 5)^2.
 (3) neutrino mass from a wrapped string: 174 GeV exp(-2 pi t)."""
import json
import numpy as np
MP = 2.4e18
loop = lambda a, c, m, lr=1, f=1 / 3: c * a * m * lr * f
kappa = lambda ms, mg, tb=5: 1e-7 * (1.2e16 / MP) * (ms / 1e3) ** 2 / (mg / 1e3) * min(1, (5 / tb) ** 2)
if __name__ == "__main__":
    o = dict(loop_GeV=dict(charm=loop(.075, 2 / 3 / np.pi, 150), strange=loop(.075, 2 / 3 / np.pi, 2.4, 50), muon=loop(.0175, 3 / 5 / 2 / np.pi, 1.75, 50)), needed_GeV=dict(charm=.55, strange=.05, muon=.103), kappa_allowed=[dict(ms=a, mg=b, tanb=t, kappa=float(kappa(a, b, t))) for a, b, t in ((1e4, 1e4, 50), (1e4, 1e3, 50), (1e5, 1e3, 5), (1e7, 1e3, 5), (3e7, 1e3, 5))], t_for_nu=float(np.log(174 / .05e-9) / 2 / np.pi), extra_light=dict(species=2, dNeff=2 * .047))
    print(json.dumps(o)); json.dump(o, open("../data/toe_pass13198_light.json", "w"), indent=1)
