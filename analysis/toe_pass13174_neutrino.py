"""Pass 13174 C: hierarchy cancels.  Dirac masses diag(e_k); neutral pairs M_kl = c_kl h_k h_l / M*.  light: m = E D^-1 c^-1 D^-1 E.  If e_k is proportional to h_k (each copy scaled by one height): m ~ c^-1, no hierarchy, large mixing.
 c: random symmetric (each entry size ~1), 200000 draws; control: e_k NOT following h_k.   compared with measured angles; exact threefold symmetry c = a 1 + b (rest)."""
import json
import numpy as np
r = np.random.default_rng(0); T = 200000; meas = dict(s12=.307, s23=.56, s13=.022, ratio=.0298)
def angles(m):
    w, U = np.linalg.eigh(m @ m.conj().transpose(0, 2, 1)); s = np.sqrt(np.maximum(w, 0)); d = s ** 2; inv = (d[:, 1] - d[:, 0]) > (d[:, 2] - d[:, 1]); o = np.where(inv[:, None], np.array([1, 2, 0]), np.array([0, 1, 2])); A = np.take_along_axis(np.abs(U) ** 2, o[:, None, :], 2); d = np.take_along_axis(d, o, 1); s13 = A[:, 0, 2]; return s13, A[:, 0, 1] / (1 - s13), A[:, 1, 2] / (1 - s13), (d[:, 1] - d[:, 0]) / np.abs(d[:, 2] - d[:, 0]), ~inv
def sym(T): c = (r.normal(size=(T, 3, 3)) + 1j * r.normal(size=(T, 3, 3))); return (c + c.transpose(0, 2, 1)) / 2
out = []; h = np.array([1e-5, 3.6e-3, 1.])
for nm, e in (("heights follow", h), ("neutrino masses alike, heights not", np.ones(3)), ("heights alike, masses not", None)):
    x = e / h if e is not None else h; x = x / x.max(); m = np.linalg.inv(sym(T)) * x[None, :, None] * x[None, None]; s13, s12, s23, R, no = angles(m); q = lambda v: [float(t) for t in np.percentile(v, [16, 50, 84])]
    out.append(dict(case=nm, s13=q(s13), s12=q(s12), s23=q(s23), ratio=q(R), normal=float(no.mean()), below_s13=float((s13 < meas["s13"]).mean()), below_ratio=float((R < meas["ratio"]).mean()), both_large=float(((s12 > .2) & (s12 < .8) & (s23 > .2) & (s23 < .8)).mean()))); print(out[-1])
a, b = 1., .4; c = a * np.eye(3) + b * (1 - np.eye(3)); w, U = np.linalg.eigh(np.linalg.inv(c)); i = int(np.argmin([abs(w - x).sum() for x in w])); tri = [float(x) for x in w]; print("exact threefold: values", np.round(w, 3), "columns^2", np.round(U ** 2, 3).tolist()); s13 = meas["s13"]; s12 = 1 / (3 * (1 - s13))
json.dump(dict(cases=out, threefold_values=tri, threefold_s12=s12, measured=meas), open("../data/toe_pass13174_neutrino.json", "w"), indent=1); print("threefold: sin^2 12 =", round(s12, 3), "measured .307")
