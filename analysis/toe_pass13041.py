"""Pass 13041.
(a) The imaginary coefficient of Pass 13040 is the i of a sine: f_odd = 2i s(x) with s real.  In terms of the real amplitude kappa of the
    sine profile, Y = Y0 + kappa Y_s.  Find kappa_Delta (pure +3) and kappa_D (pure A), their ratio, and how finely kappa_D must be set to
    reproduce the fitted factor 3.007 +- 0.023 when Delta is pure: the tuning measure d kappa / kappa.
(c) Brane couplings at points: a field localised at z0 couples to the partner modes through conj(psi12_a(z0)).  Decompose for the
    rotation-fixed points of the torus and of the one-third torus: which triplets (+3, A, B, C) and which rotation eigenvalue?
(d) Green-Schwarz positivity for the passing contents of Pass 13040: a vector j with j.j > 0, j.a < 0, j.b > 0."""
import json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
src = open(os.path.join(ROOT, "analysis", "toe_pass13039.py"), encoding="utf-8").read().split("res = []")[0]
ns = {"__file__": os.path.join(ROOT, "analysis", "toe_pass13039.py")}; exec(compile(src, "p13039", "exec"), ns)
E3, subs, cands, P3, P9, P12, G, fodd, Xg, Yg = (ns[k] for k in ("E3", "subs", "cands", "P3", "P9", "P12", "G", "fodd", "Xg", "Yg"))
A = subs["A"]; K = ns["K"]; U = ns["U"]; vecN = ns["vecN"]
phi = cands[0]; prof = np.einsum("k,kij->ij", phi.conj(), P9)
s_real = (fodd / 2j).real
Y0 = (np.einsum("iuv,uv,auv->ia", P3, prof, P12.conj()) / G ** 2).T.conj()
Ys = (np.einsum("iuv,uv,auv->ia", P3, prof * s_real, P12.conj()) / G ** 2).T.conj()
RE = E3.conj().T @ Y0; RE /= np.linalg.svd(RE, compute_uv=False)[0]; RA = A.conj().T @ Y0; RA /= np.linalg.svd(RA, compute_uv=False)[0]
co = lambda Y: (np.trace(RE.conj().T @ (E3.conj().T @ Y)) / 3, np.trace(RA.conj().T @ (A.conj().T @ Y)) / 3)
(a0, b0), (as_, bs) = co(Y0), co(Ys)
kD = -a0 / as_; kDelta = -b0 / bs
O["kappa"] = dict(plain=[str(a0), str(b0)], sine=[str(as_), str(bs)], kappa_Delta=[float(kDelta.real), float(kDelta.imag)], kappa_D=[float(kD.real), float(kD.imag)],
                  ratio=float((kDelta / kD).real))
print(f"(a) sine coordinates {np.round(as_,4)}, {np.round(bs,4)}; kappa_Delta = {kDelta:.5f}, kappa_D = {kD:.5f}, ratio {(kDelta/kD).real:.6f} (sqrt3 = {math.sqrt(3):.6f})")
Kinv = np.linalg.inv((K + K.conj().T) / 2)
def keff(Y):
    Q, _ = np.linalg.qr(Y); return float(1 / np.linalg.eigvals(Q.conj().T @ Kinv @ Q)[0].real)
kd0 = kD.real; grid = np.linspace(kd0 * 0.9, kd0 * 1.1, 401); vals = []
for k in grid:
    vals.append(3.0 / keff(Y0 + k * Ys))
vals = np.array(vals); okk = grid[np.abs(np.abs(vals) - 3.007) < 0.023]
O["tuning"] = dict(kappa_D=kd0, window=[float(okk.min()), float(okk.max())] if len(okk) else None,
                   relative_width=float((okk.max() - okk.min()) / kd0) if len(okk) else None)
print(f"(a) ratio |k_Delta/k_D| within 3.007 +- 0.023 for kappa_D in {O['tuning']['window']} -> relative window {O['tuning']['relative_width']:.4f}")
# (c) point couplings
pts = {"origin": (0, 0), "fixed (2/3,1/3)": (2 / 3, 1 / 3), "fixed (1/3,2/3)": (1 / 3, 2 / 3), "third-torus (2/9,1/9)": (2 / 9, 1 / 9),
       "third-torus (1/9,2/9)": (1 / 9, 2 / 9), "half period (1/2,0)": (.5, 0)}
nrm = np.sqrt(np.real(np.einsum("aij,aij->a", ns["vecN"](Xg, Yg, 12, 0, 0), ns["vecN"](Xg, Yg, 12, 0, 0).conj())) / G ** 2)
pc = {}
for name, (x, y) in pts.items():
    v = ns["vecN"](x, y, 12, 0, 0) / nrm; v = v.conj(); v = v / np.linalg.norm(v)
    fr = {k: float(np.linalg.norm(B.conj().T @ v) ** 2) for k, B in subs.items()}
    rot = complex(np.round(v.conj() @ U @ v, 4))
    pc[name] = dict(weights=fr, rotation_expectation=str(rot))
    print(f"(c) {name:22s} weights {{{', '.join(f'{k}: {val:.3f}' for k, val in fr.items())}}}  <U> = {rot}")
O["point_couplings"] = pc
# (d) positivity
cases = {"(0,6,4,0)": ("U", (-2, -2), (3, 3)), "(3,7,3,0)": ("odd", (3, 1), (-4, -1)), "(6,8,2,0) U": ("U", (-2, -2), (2, 3)), "(6,8,2,0) odd": ("odd", (3, 1), (-4, -2))}
def dot(L, x, y): return x[0] * y[1] + x[1] * y[0] if L == "U" else x[0] * y[0] - x[1] * y[1]
pos = {}
for name, (L, a, b) in cases.items():
    found = [(j1, j2) for j1 in range(-6, 7) for j2 in range(-6, 7) if dot(L, (j1, j2), (j1, j2)) > 0 and dot(L, (j1, j2), a) < 0 and dot(L, (j1, j2), b) > 0]
    pos[name] = dict(j_example=found[0] if found else None, count=len(found))
    print(f"(d) {name}: positivity j {pos[name]['j_example']} ({len(found)} lattice choices in the box)")
O["positivity"] = pos
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13041.json"), "w"), indent=1, default=str)
