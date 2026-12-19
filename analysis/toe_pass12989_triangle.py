"""Pass 12989.  Three shared points anywhere on the flux-3 sphere, M_q = sum_A m_A^q v_A v_A^dagger (hermitian).  Parity is a reflection of ordinary space with L <-> R; left and right families come from 6D fermions of opposite
 chirality with the same flux, so the sphere is not reflected and the points are unconstrained.  Six masses fix six sizes; three angles (th12, th13, phi) remain for |V_us|, |V_cb|, |V_ub| and the CP phase:  ONE PREDICTION.
 Bargmann phase of three spin-1 coherent states = area of the triangle.  Also: circle version with input errors."""
import itertools, json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); rg = np.random.default_rng(5); out = {}
def vec(t, p): z = math.tan(t / 2) * np.exp(1j * p); return np.array([1, math.sqrt(2) * z, z * z]) / (1 + abs(z) ** 2)
def W(x): return np.stack([vec(0, 0), vec(x[0], 0), vec(x[1], x[2])], 1)
def sizes(w, r, sg):
    t = np.log(1 / r); x = t.copy(); f = lambda y: np.log(np.sort(np.abs(np.linalg.eigvalsh((w * (sg * np.exp(y))) @ w.conj().T)))[::-1]) - t
    for _ in range(40):
        F = f(x)
        if np.abs(F).max() < 1e-9: return sg * np.exp(x)
        J = np.array([(f(x + 1e-5 * e) - F) / 1e-5 for e in np.eye(3)]).T
        try: x = x - np.clip(np.linalg.solve(J, F), -1, 1)
        except np.linalg.LinAlgError: return None
    return None
def ckm(w, su, sd, ru, rd):
    U = []
    for r, s in ((ru, su), (rd, sd)):
        m = sizes(w, r, s)
        if m is None: return None
        e, u = np.linalg.eigh((w * m) @ w.conj().T); U.append(u[:, np.argsort(-np.abs(e))])
    return U[0].conj().T @ U[1]
Jc = lambda V: (V[0, 1] * V[1, 2] * V[0, 2].conj() * V[1, 1].conj()).imag
def sind(V): a = np.abs(V); s13 = a[0, 2]; c13 = math.sqrt(1 - s13 ** 2); s12, s23 = a[0, 1] / c13, a[1, 2] / c13; return Jc(V) / (s12 * math.sqrt(1 - s12 ** 2) * s23 * math.sqrt(1 - s23 ** 2) * s13 * c13 ** 2)
ru, rd = np.array([1 / (290 * 600), 1 / 290, 1.]), np.array([1 / 1000, 1 / 50, 1.]); obs = np.array([.225, .0435, .0039]); signs = [np.array(s) for s in itertools.product((1, -1), repeat=3) if s[2] == 1]
def solve(su, sd, x0, ru=ru, rd=rd, o=obs):
    def F(x):
        V = ckm(W(x), su, sd, ru, rd); return np.full(3, 3.) if V is None else np.log(np.maximum(np.abs([V[0, 1], V[1, 2], V[0, 2]]), 1e-9) / o)
    r = least_squares(F, x0, max_nfev=50, diff_step=1e-5); return r.x if np.abs(r.fun).max() < 1e-4 else None
sol = {}
for su in signs:
    for sd in signs:
        for _ in range(8):
            x = solve(su, sd, np.array([rg.uniform(.1, 3), rg.uniform(.1, 3), rg.uniform(0, math.pi)]))
            if x is None: continue
            V = ckm(W(x), su, sd, ru, rd); a = np.abs(V); sol.setdefault((tuple(su), tuple(sd), round(abs(sind(V)), 2), round(a[2, 0], 4)), dict(su=su.tolist(), sd=sd.tolist(), x=x.tolist(), sin_delta=abs(sind(V)), Vtd=a[2, 0], Vts=a[2, 1], J=abs(Jc(V))))
S = sorted(sol.values(), key=lambda s: -s["sin_delta"]); out["solutions"] = S; print("solutions:", len(S)); [print({k: (np.round(v, 4).tolist() if not isinstance(v, list) or k == "x" else v) for k, v in s.items()}) for s in S[:8]]
out["observed"] = dict(sin_delta=.91, Vtd=.0092, J=3.6e-5, note="|V_td| and J scaled like V_cb, V_ub to 1e11 GeV")
good = [s for s in S if abs(s["sin_delta"] - .91) < .08 and abs(s["Vtd"] / .0092 - 1) < .15]; out["n_good"] = len(good); sd_ = np.array([s["sin_delta"] for s in S]); print("match sin(delta) and |V_td|:", len(good), "; all sin(delta):", np.round(sd_, 2).tolist())
# input errors on the best solution
if S:
    b = min(S, key=lambda s: abs(s["sin_delta"] - .91) + abs(math.log(s["Vtd"] / .0092))); res = []
    for _ in range(60):
        e = np.exp(rg.normal(size=4) * [.1, .04, .05, .05]); r1, r2 = np.array([ru[1] / 600 * e[0], ru[1] * e[1], 1]), np.array([rd[1] / 20 * e[2], rd[1] * e[3], 1]); o = obs * np.exp(rg.normal(size=3) * [.004, .02, .05]); x = solve(np.array(b["su"]), np.array(b["sd"]), np.array(b["x"]), r1, r2, o)
        if x is not None: V = ckm(W(x), np.array(b["su"]), np.array(b["sd"]), r1, r2); res.append((abs(sind(V)), abs(V[2, 0])))
    res = np.array(res); out["best"] = dict(**b, sin_delta_16_50_84=np.percentile(res[:, 0], [16, 50, 84]).tolist(), Vtd_16_50_84=np.percentile(res[:, 1], [16, 50, 84]).tolist(), n=len(res)); print("best with input errors:", {k: np.round(out["best"][k], 4).tolist() for k in ("x", "sin_delta_16_50_84", "Vtd_16_50_84")})
# area rule
x = np.array([.7, 1.1, .9]); w = W(x); ph = np.angle(np.vdot(w[:, 0], w[:, 1]) * np.vdot(w[:, 1], w[:, 2]) * np.vdot(w[:, 2], w[:, 0])); n = lambda t, p: np.array([math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), math.cos(t)]); A, B, C = n(0, 0), n(x[0], 0), n(x[1], x[2]); area = 2 * math.atan2(np.dot(A, np.cross(B, C)), 1 + A @ B + B @ C + C @ A); out["area_rule"] = dict(phase=float(ph), area=area); print("Bargmann phase", round(float(ph), 6), "triangle area", round(area, 6))
out["tuning"] = dict(v2_over_vp2=(174 / 9e10) ** 2, vp2_over_MG2=(9e10 / 6e16) ** 2, product=(174 / 6e16) ** 2)
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12989_triangle.json"), "w"), indent=1, default=float)
# ---- control: recover known configurations; then closest approach
ok = 0; tot = 0
for _ in range(12):
    x0 = np.array([rg.uniform(.3, 2), rg.uniform(.3, 2), rg.uniform(.2, 2.9)]); su, sd = signs[rg.integers(4)], signs[rg.integers(4)]; V = ckm(W(x0), su, sd, ru, rd)
    if V is None: continue
    tot += 1; ok += any(solve(su, sd, x0 + rg.normal(size=3) * .2, o=np.abs([V[0, 1], V[1, 2], V[0, 2]])) is not None for _ in range(4))
out["control_recovered"] = [ok, tot]; print("control: recovered", ok, "of", tot)
rec = []
for su in signs:
    for sd in signs:
        for _ in range(14):
            def F(x):
                V = ckm(W(x), su, sd, ru, rd); return np.full(3, 4.) if V is None else np.log(np.maximum(np.abs([V[0, 1], V[1, 2], V[0, 2]]), 1e-9) / obs) * np.array([8, 8, 1.])
            r = least_squares(F, [rg.uniform(.1, 3), rg.uniform(.1, 3), rg.uniform(0, math.pi)], max_nfev=40, diff_step=1e-5); V = ckm(W(r.x), su, sd, ru, rd)
            if V is not None: a = np.abs(V); rec.append((float(np.sum(r.fun ** 2)), a[0, 1], a[1, 2], a[0, 2], a[2, 0], abs(sind(V)), *np.degrees(r.x)))
rec.sort(); out["closest"] = [list(map(float, r)) for r in rec[:10]]; print("closest (chi, Vus, Vcb, Vub, Vtd, sin delta, angles):"); [print(np.round(r, 4).tolist()) for r in rec[:5]]; g = [r[3] for r in rec if abs(math.log(r[1] / .225)) < .05 and abs(math.log(r[2] / .0435)) < .05]; out["min_Vub_with_Vus_Vcb_right"] = min(g) if g else None; print("configurations with V_us, V_cb within 5%:", len(g), "smallest V_ub", out["min_Vub_with_Vus_Vcb_right"])
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12989_triangle.json"), "w"), indent=1, default=float)
