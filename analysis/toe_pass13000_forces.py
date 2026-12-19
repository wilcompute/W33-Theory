"""Pass 13000, parts 5-7.  (a) no stable rest position for points held by massless fields on CP2; (b) which fluctuations prefer 90 deg: the real-tangent energy of CP2_TREES.md in four dimensions; (c) loop of the Majorana partners; (d) groups of rank >= 6 with a 16-dimensional complex irreducible representation."""
import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis")); out = {}
# (a) radial Laplacian on CP2 (rho = 1): (1/(sin^3 d cos d)) d/dd (sin^3 d cos d G') = 1/V - delta ; G' = -(1 - sin^4 d)/(4 V sin^3 d cos d) * (2 pi^2/(pi^2/2)...) normalised below
V = math.pi ** 2 / 2; d = np.linspace(.05, 1.5, 4000); area = 2 * math.pi ** 2 * np.sin(d) ** 3 * np.cos(d); Gp = -(1 - np.sin(d) ** 4) / area; lap = np.gradient(area * Gp, d) / area; out["laplacian_times_V"] = [float((lap * V)[10:-10].min()), float((lap * V)[10:-10].max())]; print("(a) V * Laplacian of Green function away from the source:", np.round(out["laplacian_times_V"], 4), "(constant +1): charge q_i, total 0 -> Lap U_i = q_i (sum of others)/V = -q_i^2/V < 0; gravity also < 0: no minimum")
# (b) masses^2 of real modes: m^2 (1 +- c), c = f cos t.  4D loop: fermion -, boson +
c = np.linspace(-.69, .69, 277)
for Lg in (-6, -3, -1, 0, 1):   # ln(m^2/cutoff^2)
    v = sum((1 + s * c) ** 2 * (np.log(1 + s * c) + Lg) for s in (1, -1)); out[f"loop_{Lg}"] = dict(fermion_c=float(c[np.argmin(-v)]), boson_c=float(c[np.argmin(v)])); print(f"(b) ln(m^2/cut^2) = {Lg:+d}: fermion energy lowest at |c| = {abs(c[np.argmin(-v)]):.2f}, boson energy lowest at |c| = {abs(c[np.argmin(v)]):.2f}   (c = 0 is 90 deg)")
# (c) Majorana partner loop for version 12
import toe_pass12997_loops as L
x = np.array(json.load(open(os.path.join(ROOT, "data", "toe_pass13000_audit.json")))["12_1"]["x"]); n = np.array([1, np.exp(x[8]), -np.exp(x[9])]); n = n / abs(n).max() * 2.5e16; t = np.radians(np.arange(0, 181, 3)); E = []
for a in t: W = L.points(x, a); s2 = np.linalg.svd((W * n) @ W.T, compute_uv=False) ** 2; E.append(-2 / (64 * math.pi ** 2) * np.sum(s2 ** 2 * np.log(s2 / 1.6e17 ** 2)))
E = np.array(E); out["majorana"] = dict(minimum=float(np.degrees(t[E.argmin()])), amplitude=float(np.ptp(E)), curve=(E / abs(E).max()).tolist()); print("(c) neutrino-partner loop: lowest at", out["majorana"]["minimum"], "deg, highest at", float(np.degrees(t[E.argmax()])), "amplitude %.1e GeV^4 (charged partners 9e59)" % np.ptp(E))
# (d) simple Lie algebras: dimension-16 irreps (A1 spin 15/2 pseudoreal, B4 spinor real, C8 vector pseudoreal, D8 vector real, D5 spinor complex, A15 vector complex)
out["dim16"] = dict(A1="pseudoreal", B4="real", C8="pseudoreal", D8="real", D5="complex, centraliser of Pati-Salam has no U(1)", A15="complex, contains X")
# quintic anomaly of the 16 of SU(16) in 8D: Tr F^5 of one Weyl fermion is non-zero and irreducible (degree-5 Casimir exists for SU(n), n >= 5)
out["SU16_quintic"] = 1; print("(d) only SU(16) has an irreducible 16 that contains X; its 8D anomaly tr F^5 is irreducible")
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13000_forces.json"), "w"), indent=1)
