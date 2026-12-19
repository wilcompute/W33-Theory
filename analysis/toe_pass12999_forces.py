"""Pass 12999, parts 2-5.  (a) loops of the partners: size of the angle-dependent energy; (b) pair forces; (c) which flux is flat; (d) normalisation of g_X; (e) charges and the equal pair."""
import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis")); out = {}; MP = 2.435e18
import toe_pass12997_loops as L, toe_pass12996_sizes as S
z = np.array(json.load(open(os.path.join(ROOT, "data", "toe_pass12998_patterns.json")))["4_1_none"]["z"]); a = S.args(4); t = np.radians(np.arange(0, 181, 5))
def V(turn):
    W = L.points(z, turn); E = 0
    for c, n in ((a[0][0] * np.exp(z[3:6]), 3), (np.exp(z[[6, 6, 7]]), 3), (a[1] * np.exp(z[10:13]), 1)): m2 = np.linalg.eigvalsh((W * c) @ W.conj().T) ** 2 * 1e22; E += -4 * n / (64 * math.pi ** 2) * np.sum(m2 ** 2 * np.log(m2 / 1e34))
    return E
sg = np.sign(a[3]); E = np.array([V(sg * x) for x in t]); out["loop"] = dict(angle_min=float(np.degrees(t[E.argmin()])), amplitude_GeV4=float(np.ptp(E)), heaviest=float(np.exp(z[3]) * 1e11)); print("(a) partner loops: minimum at", out["loop"]["angle_min"], "deg, amplitude %.1e GeV^4, heaviest size %.1e GeV" % (np.ptp(E), out["loop"]["heaviest"]), " / (1/rho)^4 at 1.3e17, 2.3e17:", ["%.1e" % (np.ptp(E) / x ** 4) for x in (1.3e17, 2.3e17)])
# (b) distances (Fubini-Study, unit rho)
W = L.points(z, sg * math.pi / 2); o = abs(W.conj().T @ W); d = np.arccos(np.clip(o, 0, 1)); out["dist"] = [d[0, 1], d[1, 2], d[0, 2]]; print("(b) distances / rho: 12 %.3f 23 %.3f 13 %.3f" % tuple(out["dist"])); d13 = [float(np.arccos(abs(np.vdot(L.points(z, sg * x)[:, 0], L.points(z, sg * x)[:, 2])))) for x in t]; print("    d13 at turning angle 0, 90, 180:", round(d13[0], 3), round(d13[18], 3), round(d13[36], 3), "monotonic:", bool(np.all(np.diff(d13) > 0) or np.all(np.diff(d13) < 0)))
out["d13"] = d13
# (c) Lam = f^2 = k M^6, rho^2 = n^2/(6 g8^2 M^6)  ->  n^2 = 36 g8^2 M^12/Lam = 36 ghat^2/lam
out["lam_for_n"] = {n: 36 / n ** 2 for n in (3, 5, 7, 9)}; rg = np.random.default_rng(1); N = 400000
for w in (2, 3, 10):
    r = np.exp(rg.uniform(-math.log(w), math.log(w), N) * 2 + rg.uniform(-math.log(w), math.log(w), N)); n = 6 * np.sqrt(r); k = 2 * np.round((n - 1) / 2) + 1; out[f"flux_prior_{w}"] = {m: float(np.mean(k == m)) for m in (1, 3, 5, 7, 9, 11)}; print(f"(c) couplings within a factor {w} of 1: chance that the nearest odd flux is", out[f"flux_prior_{w}"])
# (d) X = +-1 on all 16 states of a family: tr X^2 = 16, normalised generator has tr T^2 = 2
for nm, g in (("g_U/sqrt8", .53 / math.sqrt(8)),): ir = math.sqrt(6) / 5 * g * MP; Mr = (math.sqrt(2) / math.pi * MP / ir) ** (1 / 3); out["unified"] = dict(gX=g, inv_rho=ir, gF=4 * ir / MP, M_rho=Mr, g8hat_X=math.sqrt(25 / 6) / Mr, B=129.4 / g ** 2, lam=36 / 25 * 25 / 6 / Mr ** 2); print("(d)", nm, {k: f"{v:.3g}" for k, v in out["unified"].items()})
# (e) differences ln(size1/size2) against charges of the right-handed partners
D = dict(U=z[3] - z[4], D=0., E=z[10] - z[11], N=-z[8]); out["ln12"] = D; A = np.array([[1, 1 / 3, .5], [1, 1 / 3, -.5], [1, -1, -.5], [1, -1, .5]]); b = np.array([D[k] for k in "UDEN"]); x, res, *_ = np.linalg.lstsq(A, b, rcond=None); out["charge_fit_residual"] = (A @ x - b).tolist(); print("(e) ln(size1/size2):", {k: round(float(v), 2) for k, v in D.items()}, "best a + b(B-L) + c T3R misses by", np.round(A @ x - b, 2))
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12999_forces.json"), "w"), indent=1, default=float)
