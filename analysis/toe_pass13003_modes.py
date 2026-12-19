"""Pass 13003, part 2.  Fermions of the right-angle mechanism.  In four dimensions a mode that feels the REAL tangent space of CP2 at point 2 needs two Weyl triplets, N ~ 3 and N' ~ 3bar.  The model has exactly these: the neutral partners of L and of L^c (exchanged by parity).
 Mass terms: M2 (w2^+ N)(w2^T N') at point 2 ; g eta_A (w_A^+ N + w_A^T N') at points A = 1, 3 with two neutral singlets eta_A ; phases of w1, w3 fixed by <1|3> > 0.
 (a) singular values; (b) one-loop energy against the turning angle for M2/g; (c) phases of the couplings left free: does the angle survive?"""
import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass12997_loops as L
out = {}; x = json.load(open(os.path.join(ROOT, "data", "toe_pass13001_threshold_3_0.6.json")))["split_c2_flux"]["x"]; rule = math.degrees(math.acos(-x[2] * math.tan(x[0]) * math.tan(x[1]))); tt = np.radians(np.arange(40, 150, .25))
def mass(t, M2, g, al=0., align=True, all_eta=False):
    w1, w2, w3 = L.points(x, t).T; w3 = w3 * (np.exp(-1j * np.angle(np.vdot(w1, w3))) if align else 1) * np.exp(1j * al); n = 9 if all_eta else 8; M = np.zeros((n, n), complex); D = M2 * np.outer(w2.conj(), w2); M[:3, 3:6] = D; M[3:6, :3] = D.T
    for k, w in enumerate((w1, w3) + ((w2,) if all_eta else ())): M[:3, 6 + k] = M[6 + k, :3] = g * w.conj(); M[3:6, 6 + k] = M[6 + k, 3:6] = g * w
    return M
def V(M, cut): s = np.linalg.svd(M, compute_uv=False) ** 2; s = s[s > 1e-18]; return -2 / (64 * math.pi ** 2) * float(np.sum(s ** 2 * (np.log(s / cut ** 2) - 1.5)))
print("flux rule", round(rule, 2)); print("(a) singular values at M2 = 100 g:", np.linalg.svd(mass(math.radians(rule), 100., 1.), compute_uv=False).round(4))
for M2 in (0, 1, 2, 3, 5, 10, 30, 100):
    r = {}
    for cut in (1e2, 1e3): E = np.array([V(mass(t, M2, 1.), max(cut, 10. * M2)) for t in tt]); r[cut] = float(np.degrees(tt[E.argmin()]))
    out[f"M2_{M2}"] = r; print(f"(b) M2/g = {M2}: lowest energy at {r}")
A = np.radians(np.arange(0, 180, 2.)); E = np.array([[V(mass(t, 30., 1., al), 1e3) for al in A] for t in tt[::8]]); m = E.min(1); out["free_phase"] = dict(angle=float(np.degrees(tt[::8][m.argmin()])), spread=float(np.ptp(m) / np.ptp(E))); print("(c) phases free: best angle", out["free_phase"]["angle"], "| remaining dependence on the angle / total", round(out["free_phase"]["spread"], 4))
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13003_modes.json"), "w"), indent=1)
# (d) N and N' vanish at point 2 (boundary condition = M2 above the cutoff): only the parts orthogonal to w2 couple
def proj(t, al, frac):
    w1, w2, w3 = L.points(x, t).T; e = [w - w2 * np.vdot(w2, w) for w in (w1, w3 * np.exp(-1j * frac * np.angle(np.vdot(w1, w3))) * np.exp(1j * al))]; M = np.zeros((8, 8), complex)
    for k, w in enumerate(e): M[:3, 6 + k] = M[6 + k, :3] = w.conj(); M[3:6, 6 + k] = M[6 + k, 3:6] = w
    return M
res = {}
for nm, frac in (("phases along 1-3 (flux rule)", 1.), ("democratic, 2/3", 2 / 3), ("phases through 2", 0.)):
    E = np.array([V(proj(t, 0., frac), 1e2) for t in tt]); res[nm] = dict(angle=float(np.degrees(tt[E.argmin()])), amplitude=float(np.ptp(E))); print("(d)", nm, res[nm])
amp = res["phases along 1-3 (flux rule)"]["amplitude"]; gmin = (10 * 1.7e62 / amp) ** .25; res["g_needed_GeV"] = gmin; print("    coupling mass g needed to beat the neutrino-partner loop tenfold: %.1e GeV (1/rho about 1e17)" % gmin); out["boundary"] = res; json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13003_modes.json"), "w"), indent=1)
