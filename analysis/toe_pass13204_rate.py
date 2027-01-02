"""Pass 13204 K: how fast does the one remaining slow channel act?  u u d e through heavy partners:  strength lam/M, closed by a loop with a heavy top, a heavy tau and the partner of the Higgs (mass mu = m):
 C6 = (lam/M) * y_t y_tau V_ts R / (16 pi^2 m);  rate p -> K nu = m_p (1-mK^2/mp^2)^2 (beta C6)^2 / (32 pi f^2).  beta = .0144 GeV^3 (lattice), f = .1305 GeV, limit 5.9e33 years.  order of magnitude only."""
import json, math
def life(lam, m, M=2e16, tb=1.5, R=2., yt=.6, Vts=.04):
    ytau = .01 * math.sqrt(1 + tb * tb); C = lam / M * yt * ytau * Vts * R / (16 * math.pi ** 2 * m); G = .9383 * (1 - (.4937 / .9383) ** 2) ** 2 * (.0144 * C) ** 2 / (32 * math.pi * .1305 ** 2); return 6.582e-25 / G / 3.156e7
o = []
for tb in (1.5, 10, 40):
    for m in (1e3, 1e4, 1e5, 1e6, 1e9): t = life(1, m, tb=tb); o.append(dict(tb=tb, partner=m, years_at_lam_1=t, lam_max=math.sqrt(t / 5.9e33))); print(tb, "%.0e" % m, "life %.1e yr at lam=1" % t, "largest allowed lam %.1e" % o[-1]["lam_max"])
json.dump(o, open("../data/toe_pass13204_rate.json", "w"), indent=1)
