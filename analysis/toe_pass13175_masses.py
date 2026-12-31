"""Pass 13175 A,D: family masses.  M_kl = h [ b J + a 1 + noise ]: J = all ones (forces cannot tell families apart, equal heights), a = what is left of the family phase.
 (1) eigenvalues.  (2) one small number d: M = J/3 + d x random; up and down tables with their own d fitted to charm/top, strange/bottom; what follows for up/top, down/bottom and the three quark mixings?
 (3) charged leptons the same with d from mu/tau; neutrinos: 'plain' = general table (13174 anarchy), 'kept' = family phase kept (diagonal in the family basis).  third angle?   measured values at high energy (approx.)"""
import json
import numpy as np
r = np.random.default_rng(0); T = 100000; J = np.ones((3, 3)) / 3
def rnd(T): return (r.normal(size=(T, 3, 3)) + 1j * r.normal(size=(T, 3, 3))) / np.sqrt(2)
def dec(M): w, U = np.linalg.eigh(M @ M.conj().transpose(0, 2, 1)); return np.sqrt(np.maximum(w, 0)), U
def fitd(t, base=J):
    lo, hi = 1e-5, .5
    for _ in range(25): d = (lo * hi) ** .5; w, _U = dec(base + d * rnd(4000)); lo, hi = (d, hi) if np.median(w[:, 1] / w[:, 2]) < t else (lo, d)
    return d
q = lambda v: [float(x) for x in np.percentile(v, [5, 50, 95])]; pv = lambda v, x: float(2 * min((v < x).mean(), (v > x).mean()))
MEAS = dict(ct=.0036, ut=7e-6, sb=.019, db=9.5e-4, mutau=.0588, etau=2.8e-4, us=.225, cb=.041, ub=.0037)
if __name__ == "__main__":
    res = dict(exact=np.linalg.eigvalsh(.02 * np.eye(3) + J).tolist(), measured=MEAS)
    for tag, base in (("equal", J), ("no rule", 0 * J)):
        if tag == "equal": du, dd, dl = fitd(MEAS["ct"]), fitd(MEAS["sb"]), fitd(MEAS["mutau"])
        else: du = dd = dl = 1.
        wu, Uu = dec(base + du * rnd(T)); wd, Ud = dec(base + dd * rnd(T)); V = np.abs(Uu.conj().transpose(0, 2, 1) @ Ud); o = {"d_up": du, "d_down": dd, "d_lepton": dl}
        for n, v in (("ct", wu[:, 1] / wu[:, 2]), ("ut", wu[:, 0] / wu[:, 2]), ("sb", wd[:, 1] / wd[:, 2]), ("db", wd[:, 0] / wd[:, 2]), ("us", V[:, 0, 1]), ("cb", V[:, 1, 2]), ("ub", V[:, 0, 2])): o[n] = dict(range=q(v), measured=MEAS[n], p=pv(v, MEAS[n]))
        wl, Ul = dec(base + dl * rnd(T)); o["etau"] = dict(range=q(wl[:, 0] / wl[:, 2]), measured=MEAS["etau"], p=pv(wl[:, 0] / wl[:, 2], MEAS["etau"]))
        for nm in ("plain", "kept"):
            if nm == "plain": c = rnd(T); wn, Un = dec((c + c.transpose(0, 2, 1)) / 2)
            else: Un = np.broadcast_to(np.eye(3), (T, 3, 3))
            P = np.abs(Ul.conj().transpose(0, 2, 1) @ Un) ** 2; s13 = P[:, 0, 2]; s12 = P[:, 0, 1] / (1 - s13); s23 = P[:, 1, 2] / (1 - s13); ok = (abs(s12 - .309) < .05) & (abs(s23 - .55) < .1); o["lepton_" + nm] = dict(s13=q(s13), below=float((s13 < .022).mean()), s12=q(s12), s23=q(s23), tau_row=np.percentile(P[:, 2], 50, axis=0).tolist(), s13_given_others=q(s13[ok]), below_given=float((s13[ok] < .0225).mean()))
        res[tag] = o; print(tag); [print("  ", k, v) for k, v in o.items()]
    json.dump(res, open("../data/toe_pass13175_masses.json", "w"), indent=1)
