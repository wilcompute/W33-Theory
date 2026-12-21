"""Pass 13040.
(1) The fixed mix of Pass 13039 and the factor 3.  With partner masses K (+3 on the Delta-type triplet, -1 on triplet A), a coupling that
    lands in a mixed copy V sees the seesaw factor k_eff = [V^+ K^-1 V]^-1.  Compute k_eff for the plain image (Higgs phi#0) and the
    odd-profile image, their ratio, and compare with the fitted c = 3.007 +- 0.023 (Pass 13027).
(2) Multiplicity space: the +3 (+) A block is C^2 (x) triplet.  Each coupling is a vector in C^2.  Which ratio c of the two couplings
    (plain + c * odd) lands purely in +3, or purely in A?
(3) 6D Green-Schwarz conditions for SO(10) with one tensor (Kumar-Morrison-Taylor form, lambda = 2 for SO(N)):
    B_adj = sum x_R B_R;  a.b = (lambda/6)(A_adj - sum x_R A_R);  b.b = (lambda^2/3)(sum x_R C_R - C_adj);  a.a = 9 - T.
    Scan hyper content (n10, n16, n45, n54) and test for integer b in the T = 1 lattices U (even) and diag(1,-1) (odd, a = (3,1)).
(4) Shape response to neutral sources: two point sources of strengths q1, q2 at fixed lattice coordinates; interaction energy
    q1 q2 G(z1 - z2; tau) with the fixed-area torus Green's function; gradient in tau at omega (nonzero: matter moves the shape)."""
import itertools, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
src = open(os.path.join(ROOT, "analysis", "toe_pass13039.py"), encoding="utf-8").read().split("res = []")[0]
ns = {"__file__": os.path.join(ROOT, "analysis", "toe_pass13039.py")}; exec(compile(src, "p13039", "exec"), ns)
E3, subs, cands, P3, P9, P12, G, fodd, Xg = ns["E3"], ns["subs"], ns["cands"], ns["P3"], ns["P9"], ns["P12"], ns["G"], ns["fodd"], ns["Xg"]
A = subs["A"]; Kmat = ns["K"]
phi = cands[0]; prof = np.einsum("k,kij->ij", phi.conj(), P9)
Y0 = (np.einsum("iuv,uv,auv->ia", P3, prof, P12.conj()) / G ** 2).T.conj()
Y1 = (np.einsum("iuv,uv,auv->ia", P3, prof * fodd, P12.conj()) / G ** 2).T.conj()
Kinv = np.linalg.inv((Kmat + Kmat.conj().T) / 2)
def keff(Y):
    Q, _ = np.linalg.qr(Y); M = Q.conj().T @ Kinv @ Q; ev = np.linalg.eigvals(M); return [float(1 / e.real) for e in ev]
k0, k1 = keff(Y0), keff(Y1)
O["k_eff"] = dict(plain=k0, odd=k1, ratio_odd_over_plain=k1[0] / k0[0], fitted_c=[3.007, 0.023], pull=(abs(k1[0] / k0[0]) - 3.007) / 0.023)
print("(1) k_eff plain", np.round(k0, 4), " odd", np.round(k1, 4), f" ratio {k1[0]/k0[0]:.4f} vs fitted 3.007 +- 0.023 -> {O['k_eff']['pull']:.1f} sigma")
w = (math.sqrt(3) - 1) / 2; print(f"(1) analytic: plain 1/(w/3-(1-w)) = {1/(w/3-(1-w)):.4f}, odd 1/((1-w)/3-w) = {1/((1-w)/3-w):.4f}")
# (2) multiplicity coordinates: reference intertwiners from Y0
RE = E3.conj().T @ Y0; RE /= np.linalg.svd(RE, compute_uv=False)[0]; RA = A.conj().T @ Y0; RA /= np.linalg.svd(RA, compute_uv=False)[0]
def coords(Y): return np.trace(RE.conj().T @ (E3.conj().T @ Y)) / 3, np.trace(RA.conj().T @ (A.conj().T @ Y)) / 3
a0, b0 = coords(Y0); a1, b1 = coords(Y1)
resid = float(np.linalg.norm(E3.conj().T @ Y1 - a1 * RE) + np.linalg.norm(A.conj().T @ Y1 - b1 * RA)) / float(np.linalg.norm(Y1))
c_pure_plus3 = -b0 / b1; c_pure_A = -a0 / a1
O["multiplicity"] = dict(plain=[str(np.round(a0, 6)), str(np.round(b0, 6))], odd=[str(np.round(a1, 6)), str(np.round(b1, 6))], residual=resid,
                         c_pure_plus3=[abs(c_pure_plus3), float(np.angle(c_pure_plus3, deg=True))], c_pure_A=[abs(c_pure_A), float(np.angle(c_pure_A, deg=True))])
print(f"(2) coordinates plain {np.round(a0,4)},{np.round(b0,4)}  odd {np.round(a1,4)},{np.round(b1,4)}  (residual {resid:.1e})")
print(f"(2) plain + c*odd is pure +3 for |c| = {abs(c_pure_plus3):.4f}, arg {np.angle(c_pure_plus3, deg=True):.2f} deg; pure A for |c| = {abs(c_pure_A):.4f}, arg {np.angle(c_pure_A, deg=True):.2f} deg")

# (3) Green-Schwarz scan
W10 = [s * np.eye(5)[i] for i in range(5) for s in (1, -1)]
W16 = [np.array(t) / 2 for t in itertools.product((1, -1), repeat=5) if np.prod(t) > 0]
W45 = [s1 * np.eye(5)[i] + s2 * np.eye(5)[j] for i in range(5) for j in range(i + 1, 5) for s1 in (1, -1) for s2 in (1, -1)] + [np.zeros(5)] * 5
W54 = [W10[a] + W10[b] for a in range(10) for b in range(a, 10)]; W54.pop([k for k, x in enumerate(W54) if np.allclose(x, 0)][0])
reps = {"10": W10, "16": W16, "45": W45, "54": W54}; coef = {}
rng = np.random.default_rng(2); Hs = rng.normal(size=(30, 5))
for r, Wr in reps.items():
    Wr = np.array(Wr); rows = []; y2 = []; y4 = []
    for h in Hs:
        v2 = np.sum((np.array(W10) @ h) ** 2); v4 = np.sum((np.array(W10) @ h) ** 4)
        rows.append([v4, v2 ** 2]); y4.append(np.sum((Wr @ h) ** 4)); y2.append(np.sum((Wr @ h) ** 2) / v2)
    B_, C_ = np.linalg.lstsq(np.array(rows), np.array(y4), rcond=None)[0]; coef[r] = dict(A=round(float(np.mean(y2)), 6), B=round(float(B_), 6), C=round(float(C_), 6))
print("(3) A, B, C:", coef)
lam = 2; sols = []
for n10, n16, n45, n54 in itertools.product(range(0, 9), range(3, 10), range(2, 5), range(0, 2)):
    if abs(coef["45"]["B"] - (n10 * coef["10"]["B"] + n16 * coef["16"]["B"] + n45 * coef["45"]["B"] + n54 * coef["54"]["B"])) > 1e-9: continue
    sA = n10 * coef["10"]["A"] + n16 * coef["16"]["A"] + n45 * coef["45"]["A"] + n54 * coef["54"]["A"]
    sC = n10 * coef["10"]["C"] + n16 * coef["16"]["C"] + n45 * coef["45"]["C"] + n54 * coef["54"]["C"]
    ab = lam / 6 * (coef["45"]["A"] - sA); bb = lam ** 2 / 3 * (sC - coef["45"]["C"])
    found = []
    # even lattice U: a = (-2,-2), x.y = x1 y2 + x2 y1
    for b1 in range(-12, 13):
        for b2 in range(-12, 13):
            if abs(-2 * b2 - 2 * b1 - ab) < 1e-9 and abs(2 * b1 * b2 - bb) < 1e-9: found.append(("U", b1, b2))
            if abs(3 * b1 - b2 - ab) < 1e-9 and abs(b1 * b1 - b2 * b2 - bb) < 1e-9: found.append(("odd", b1, b2))
    V = 45; H = n10 * 10 + n16 * 16 + n45 * 45 + n54 * 54
    sols.append(dict(n10=n10, n16=n16, n45=n45, n54=n54, a_dot_b=ab, b_dot_b=bb, b=found, H_charged=H, H0=273 - 29 + V - H))
ok = [s for s in sols if s["b"] and s["H0"] >= 0]
O["green_schwarz"] = dict(coefficients=coef, irreducible_ok=len(sols), with_integer_b=ok[:20], minimal_model=[s for s in sols if (s["n10"], s["n16"], s["n45"], s["n54"]) == (1, 3, 2, 0)])
print(f"(3) contents passing tr F^4: {len(sols)}; with integer b and H0 >= 0: {len(ok)}")
for s in ok[:12]: print("    ", {k: s[k] for k in ("n10", "n16", "n45", "n54", "a_dot_b", "b_dot_b", "H0")}, s["b"][:2])
print("(3) model (1,3,2,0):", O["green_schwarz"]["minimal_model"])

# (4) shape response to two neutral sources
wq = np.exp(2j * np.pi / 3)
def Gtor(dx, dy, tau, P=40):
    p1, p2 = np.meshgrid(np.arange(-P, P + 1), np.arange(-P, P + 1), indexing="ij"); m = (p1 != 0) | (p2 != 0)
    k2 = np.abs(p1 * tau - p2) ** 2 / tau.imag            # fixed unit area
    return float(np.sum(np.cos(2 * np.pi * (p1[m] * dx + p2[m] * dy)) / (4 * np.pi ** 2 * k2[m])))
resp = {}
for name, (dx, dy) in {"half period (1/2,0)": (.5, 0), "third (1/3,0)": (1 / 3, 0), "fixed points (2/3,1/3)": (2 / 3, 1 / 3), "near (0.1,0)": (.1, 0)}.items():
    h = 1e-4; g0 = Gtor(dx, dy, wq)
    gx = (Gtor(dx, dy, wq + h) - Gtor(dx, dy, wq - h)) / (2 * h); gy = (Gtor(dx, dy, wq + 1j * h) - Gtor(dx, dy, wq - 1j * h)) / (2 * h)
    resp[name] = dict(G=g0, dG_dRe_tau=gx, dG_dIm_tau=gy)
    print(f"(4) sources at separation {name}: G {g0:+.4f}, dG/dRe tau {gx:+.4f}, dG/dIm tau {gy:+.4f}")
O["source_response"] = resp
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13040.json"), "w"), indent=1, default=str)
