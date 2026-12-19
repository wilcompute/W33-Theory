"""Pass 12995, part 5.  (a) fair control: JOINT fit (points may move) to random neutrino data against the real data, same procedure from the quark-only points.
 (b) two-qutrit test: can the three family points be one state hit by two Pauli operators (v, Dv, D'v)?  (c) energetics of the turning angle: one-loop partner energy, and an energy symmetric under inversion at point 2."""
import itertools, json, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass12995_nufit7 as Nf, toe_pass12995_real as Re
from toe_pass12994_predict import quark
Jn = Nf.Jn; T7, E7 = Nf.T7, Nf.E7; out = {}; D = json.load(open(os.path.join(ROOT, "data", "toe_pass12995_joint.json")))["12"]; P = json.load(open(os.path.join(ROOT, "data", "toe_pass12994_predict.json")))["constrained_12"]
q, turn = (np.sign(D["up"]), np.sign(D["down"])), D["turn"]
r0 = least_squares(lambda z: Jn.pulls(z, *q, (1., turn)), D["x"][:8], x_scale="jac"); X0 = r0.x; W0 = quark(X0, *q, (1., turn))[3]; print("quark-only start chi2", round(2 * r0.cost, 2))
def joint(T):
    best = (9e9, None)
    for row in Re.scan(W0, T, E7, 3):
        n = np.array(row[9:12]); n = n / n[0]; a = (q, np.sign(row[12:15]), np.sign(n[1:]), turn)
        try: r = least_squares(lambda z: Jn.res(z, *a, T=T), np.r_[X0, np.log(abs(n[1:]))], x_scale="jac", max_nfev=60)
        except ValueError: continue
        if 2 * r.cost < best[0]: best = (2 * r.cost, r.x)
    return best[0]
real = joint(T7); rg = np.random.default_rng(8); C = []
for _ in range(int(os.environ.get("NC", 60))):
    z = np.linalg.qr(rg.normal(size=(3, 3)) + 1j * rg.normal(size=(3, 3)))[0]; b = abs(z) ** 2; C.append(joint(np.array([b[0, 1] / (1 - b[0, 2]), b[0, 2], b[1, 2] / (1 - b[0, 2]), np.exp(rg.uniform(np.log(.01), np.log(.1)))])))
C = np.array(C); out["joint_control"] = dict(real=real, random=C.tolist(), as_good=int(np.sum(C <= real)), n=len(C)); print("(a) real data", round(real, 2), "| random as good:", int(np.sum(C <= real)), "of", len(C), "quantiles", np.percentile(C, [1, 5, 25, 50]).round(1), flush=True)
# (b)
w = np.exp(2j * np.pi / 3); X = np.roll(np.eye(3), 1, 0); Z = np.diag([1, w, w * w]); inv = lambda A: np.array([*(abs(A[[0, 0, 1], [1, 2, 2]])), np.angle(A[0, 1] * A[1, 2] * A[2, 0])]); Wt = quark(np.array(D["x"][:8]), *q, (1., turn))[3]; res = {}
for nm, (A, B) in (("commuting X, X^2", (X, X @ X)), ("non-commuting X, Z", (X, Z)), ("non-commuting X, Z^2", (X, Z @ Z))):
    b = 9.
    for p in itertools.permutations(range(3)):
        G = inv(Wt[:, p].conj().T @ Wt[:, p])
        for _ in range(12):
            def F(y): v = y[:3] + 1j * y[3:]; v = v / np.linalg.norm(v); U = np.stack([v, A @ v, B @ v], 1); g = inv(U.conj().T @ U); return np.r_[g[:3] - G[:3], np.sin((g[3] - G[3]) / 2) * .1]
            b = min(b, float(np.abs(least_squares(F, rg.normal(size=6)).fun).max()))
    res[nm] = b
out["two_qutrit_orbit_misfit"] = res; print("(b) worst overlap misfit of best Pauli-orbit triple:", {k: round(v, 3) for k, v in res.items()})
# (c)
x = np.array(D["x"][:8]); ph = np.linspace(0, np.pi, 7)
def E1(phi): W = quark(x, *q, (1., phi))[3]; o = []; [o.append(np.linalg.eigvalsh((W * c) @ W.conj().T)) for c in (np.array(D["up"]), np.array(D["down"]))]; return -sum(float(np.sum(m ** 4 * np.log(m ** 2 / 1e10))) for m in o)
e = np.array([E1(p) for p in ph]); out["one_loop_energy"] = ((e - e[0]) / np.ptp(e)).tolist(); print("(c) one-loop energy against turning angle 0..180 (scaled):", np.round(out["one_loop_energy"], 3))
def E2(phi, s): W = quark(x, *q, (1., phi))[3]; W2 = W.copy(); R = np.diag([1, -1, -1]); g = [abs(np.vdot(W[:, 0], k @ W[:, 2])) ** 2 for k in (np.eye(3), R)]; return sum(g_ ** s for g_ in g)
for s in (2, 4): v = [E2(p, s) for p in ph]; print("    energy with mirror image, convex power", s, "minimum at", round(np.degrees(ph[int(np.argmin(v))]))); out[f"mirror_{s}"] = v
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12995_control.json"), "w"), indent=1, default=float)
