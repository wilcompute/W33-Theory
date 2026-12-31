"""Pass 13175 A2: the equal table once more, in STEPS.  M = J/3 + d * (one more table of rank one, random directions) + d^2 * random.  One number d per kind, fixed by second/third mass.
 Not used in the fit: first/third mass, three mixings.  (this form was tried AFTER the one-number form of toe_pass13175_masses.py failed)"""
import json
import numpy as np
from toe_pass13175_masses import J, rnd, dec, MEAS, q, pv
r = np.random.default_rng(5)
def tab(d, T): v, w = [(r.normal(size=(T, 3)) + 1j * r.normal(size=(T, 3))) / np.sqrt(2) for _ in range(2)]; return J + d * v[:, :, None] * w[:, None, :].conj() + d * d * rnd(T)
def fit(t):
    lo, hi = 1e-5, .5
    for _ in range(25): d = (lo * hi) ** .5; w, _u = dec(tab(d, 4000)); lo, hi = (d, hi) if np.median(w[:, 1] / w[:, 2]) < t else (lo, d)
    return d
T = 100000; du, dd, dl = fit(MEAS["ct"]), fit(MEAS["sb"]), fit(MEAS["mutau"]); wu, Uu = dec(tab(du, T)); wd, Ud = dec(tab(dd, T)); wl, Ul = dec(tab(dl, T)); V = np.abs(Uu.conj().transpose(0, 2, 1) @ Ud); o = dict(d_up=du, d_down=dd, d_lepton=dl)
for n, v in (("ut", wu[:, 0] / wu[:, 2]), ("db", wd[:, 0] / wd[:, 2]), ("etau", wl[:, 0] / wl[:, 2]), ("us", V[:, 0, 1]), ("cb", V[:, 1, 2]), ("ub", V[:, 0, 2])): o[n] = dict(range=q(v), measured=MEAS[n], p=pv(v, MEAS[n])); print(n, o[n])
P = np.abs(Ul.conj().transpose(0, 2, 1)) ** 2; o["s13_kept"] = dict(range=q(P[:, 0, 2]), below=float((P[:, 0, 2] < .022).mean())); print(o["s13_kept"], du, dd, dl); json.dump(o, open("../data/toe_pass13175_steps.json", "w"), indent=1)
