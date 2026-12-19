"""Pass 12993.  Two-loop theta when x_L = X(+s), x_R = X(-s) (B-L odd local coupling, best fit of Pass 12992).  Left and right pieces no longer cancel, so the parity-EVEN logarithmic part counts:
   theta ~ (16 pi^2)^-2 sum_c ln(M_c) [T_c(+s) - T_c(-s)],  T_c = sum_ab Im Tr(A_u^a A_u^b B_d^c).  The O(1) loop coefficient is NOT computed."""
import itertools, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G = {"__file__": os.path.join(ROOT, "analysis", "x.py")}; exec(open(os.path.join(ROOT, "analysis", "toe_pass12992_odd.py"), encoding="utf-8").read().split("for nm, t, odd in")[0], G); W, V_, v_, signs, ob, ru, rd = (G[k] for k in ("W", "V_", "v_", "signs", "ob", "ru", "rd")); r = json.load(open(os.path.join(ROOT, "data", "toe_pass12992_odd.json")))["B-L odd, 1 : -1/2"]; y = np.r_[np.radians(r["angles"]), r["s_u"]]; out = {}; sc = []
for su, sd in itertools.product(signs, signs):
    V = V_(y, (1, -.5), su, sd, True)
    if V is not None: sc.append((float(np.sum((np.log(v_(V)) - np.log(ob)) ** 2)), len(sc), su, sd))
d0, _, su, sd = min(sc); out["mixing_misfit"] = d0; w = W(y[:3]); P = np.outer(w[:, 2], w[:, 2].conj()); E = np.eye(3); s = y[3]
def masses(rr, sg, s):
    L, R = np.linalg.inv(E + s * P), np.linalg.inv(E - s * P); t = np.log(1 / rr); x = t.copy(); f = lambda q: np.log(np.linalg.svd(((R @ w) * (sg * np.exp(q))) @ (L @ w).conj().T, compute_uv=False)) - t
    for _ in range(60): F = f(x); x = x - np.clip(np.linalg.solve(np.array([(f(x + 1e-5 * e) - F) / 1e-5 for e in E]).T, F), -1, 1)
    e, u = np.linalg.eigh((w * (sg * np.exp(x))) @ w.conj().T); k = np.argsort(-np.abs(e)); return np.abs(e[k]), u[:, k]
Mu, Uu = masses(ru, su, s); Md, Ud = masses(rd, sd, -.5 * s); lg = np.log(Md / Md.min())
def Tc(sg, light):
    xu, xd = (E + sg * s * P) @ Uu, (E - sg * .5 * s * P) @ Ud; xi = np.linalg.inv(xd); A = sum(np.outer(xu[:, a], xu[:, a].conj()) for a in light); return np.array([np.trace(A @ A @ np.outer(xd[:, c], xi[c])).imag for c in range(3)])
for nm, light in (("light top partner only", (2,)), ("two lightest", (1, 2))): T = Tc(1, light) - Tc(-1, light); th = float(T @ lg) / (16 * math.pi ** 2) ** 2; out[nm] = dict(theta=th, dn=1.5e-16 * abs(th), over_limit=abs(th) / 1.2e-10); print(nm, {k: f"{v:.2e}" for k, v in out[nm].items()})
print("misfit of reused solution", round(d0, 5)); json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12993_kill.json"), "w"), indent=1, default=float)
