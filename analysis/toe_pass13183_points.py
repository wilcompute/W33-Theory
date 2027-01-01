"""Pass 13183 A: special points.  Two hidden directions as a torus with a Z3 rotation (three special points).  E8 in the bulk, one chiral fermion with the 248 labels.
 rotation twist P: third turn that leaves E6 x SU(3)_F.  248 = (78,1)+(1,8) [P=1] + (27,3) [P=w] + cc [P=w^2].  light left-handed fermions: P = w.  light scalars (gauge field along the torus): P = w.
 (1) turns W around the torus that commute with P (order three): E6 part left, light matter per family.
 (2) turns W that do not commute: t in the six directions moved by P; energy of winding walks sum_n |n1+n2 w|^-6 tr248(W^n), positive factor when matter outweighs carriers."""
import itertools, json
import numpy as np
from scipy.optimize import minimize
E8 = np.array([[s * (k == i) + u * (k == j) for k in range(8)] for i in range(8) for j in range(i) for s in (1, -1) for u in (1, -1)] + [[x / 2 for x in s] for s in itertools.product((1, -1), repeat=8) if np.prod(s) > 0])
def four_a2():
    out = []; R = E8
    for _ in range(4): a = R[0]; b = R[np.isclose(R @ a, -1)][0]; out.append((a, b)); R = R[np.isclose(R @ a, 0) & np.isclose(R @ b, 0)] if len(out) < 4 else R
    return out
A2 = four_a2(); s = lambda a: np.eye(8) - np.outer(a, a); w = np.eye(8)
for a, b in A2[:3]: w = w @ s(a) @ s(b)
Q = np.linalg.svd(np.array([x for p in A2[:3] for x in p]))[2][:6]                          # the six moved directions
fund = lambda a, b: np.array([(2 * a + b) / 3, (b - a) / 3, -(a + 2 * b) / 3])
def commuting():
    F = fund(*A2[3]); v = A2[3][0] - A2[3][1]; lev = np.round(E8 @ v).astype(int) % 3; e6 = np.all(np.isclose(E8 @ np.array(A2[3]).T, 0), 1); m = lev == 1; fam = np.argmax(E8[m] @ F.T, 1); out = {}
    B = np.array([[1, -1, 0, 0, 0, 0, 0, 0]] + [[0] * i + [1, -1] + [0] * (6 - i) for i in range(1, 6)] + [[0] * 5 + [1, 1, 0], [-.5] * 8]); B[6] = [0, 0, 0, 0, 0, 1, 1, 0]
    for c in itertools.product(range(3), repeat=8):
        u = np.array(c) @ B; ph = np.round(E8 @ u).astype(int) % 3; z = ph == 0; k = (int(8 + 1.5 * z.sum() - 120), int(6 + (z & e6).sum()), int(8 + (z & (lev == 0)).sum()), tuple(sorted(int(x) for x in np.bincount(fam[z[m]], minlength=3)))); out[k] = out.get(k, 0) + 1
    return dict(P_forces=int(8 + (lev == 0).sum()), P_matter=int(m.sum()), per_family=[int(x) for x in np.bincount(fam, minlength=3)], list=[dict(tr248=k[0], E6_part=k[1], forces=k[2], matter_per_family=k[3], number=v) for k, v in sorted(out.items())])
N = [(a, b, (a * a - a * b + b * b) ** -3.) for a in range(-5, 6) for b in range(-5, 6) if 0 < a * a - a * b + b * b <= 16 and (a > 0 or a == 0 and b > 0)]
X1, X2 = E8 @ Q.T, E8 @ w @ Q.T
def V(t):
    p, q = X1 @ t, X2 @ t; e = 0; g = np.zeros(6)
    for a, b, c in N: f = a * p + b * q; e += 2 * c * (8 + np.cos(f).sum()); g -= 2 * c * (a * np.sin(f) @ X1 + b * np.sin(f) @ X2)
    return e, g
def moved(n=60):
    r = np.random.default_rng(0); R = [minimize(V, r.uniform(-9, 9, 6), jac=True, method="BFGS", options=dict(gtol=1e-9)) for _ in range(n)]; o = min(R, key=lambda z: z.fun); z = (abs(np.exp(1j * X1 @ o.x) - 1) < 1e-4) & (abs(np.exp(1j * X2 @ o.x) - 1) < 1e-4); mv = ~np.all(np.isclose(E8 @ Q.T, 0), 1); k = int((z & mv).sum()); tr = [float(8 + np.cos(X1 @ o.x).sum()), float(8 + np.cos((X1 + X2) @ o.x).sum()), float(8 + np.cos((X1 - X2) @ o.x).sum())]
    return dict(energy=float(o.fun), energy_no_turn=float(V(np.zeros(6))[0]), forces=8 + k // 3, matter=3 + k // 3, hits=int(sum(x.fun < o.fun + 1e-6 for x in R)), traces=tr)
if __name__ == "__main__":
    o = dict(order_three=float(abs(w @ w @ w - np.eye(8)).max()), fixed=int((abs(E8 @ w.T - E8).max(1) < 1e-9).sum()), commuting=commuting(), moved=moved()); R = [minimize(lambda t: 8 + np.cos(E8 @ t).sum(), np.random.default_rng(k).uniform(-9, 9, 8), method="BFGS") for k in range(20)]; b = min(R, key=lambda z: z.fun); o["circle_E8"] = dict(lowest_trace=float(b.fun), forces=int(8 + (abs(np.exp(1j * E8 @ b.x) - 1) < 1e-4).sum())); print(json.dumps(o)); json.dump(o, open("../data/toe_pass13183_points.json", "w"), indent=1)
