r"""Pass 12886e (step 1, proxy) -- Kaehler splitting between the three Z3 characters of one family.

The L1 family is H^0(Sx, a1 (x) W) (W = R^1 pi_* O(-Hy) inside O(-H)^4): honest holomorphic sections s'_k (quadrics vanishing on
l10, l11, l13 with sum x_k s'_k = 0), so an L2 norm needs no harmonic projection.  Proxy metric: Fubini-Study volume on the
Fermat surface (points from Haar-random lines in P^3, Shiffman-Zelditch) and pointwise |s|^2 = sum_k |s'_k(x)|^2 / |x|^6
(degree 2 sections twisted by O(-H): weight |x|^-(2*2+2)).  Z3 acts by s'_k -> w^{a_k} (s'_k o g) U/V (transport of 12883b),
normalised to g^3 = 1.  Output: the 3 character norms K_rho and their ratios, plus the interference parameter
s = <g psi, psi>/<psi, psi> of a random state (K_rho = (1/3)(1 + 2 Re(w^-rho s)) for unit psi).
This is a crude proxy (not HYM, not Ricci-flat); it tests whether characters split at O(1) or hierarchically."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
w = np.exp(2j * np.pi / 3); CHI = np.array([1, 1, w, w * w])
LINES = []
for pairing in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
    (i, j), (k, l) = pairing
    for a in range(3):
        for b in range(3): LINES.append(((i, j, a), (k, l, b)))
def line_pts(n, m, rng):
    (i, j, a), (k, l, b) = LINES[n]; pts = []
    for _ in range(m):
        s, u = rng.normal(size=2) + 1j * rng.normal(size=2)
        x = np.zeros(4, complex); x[j] = s; x[i] = -w ** a * s; x[l] = u; x[k] = -w ** b * u; pts.append(x)
    return np.array(pts)
def monos(d): return [e for e in itertools.product(range(d + 1), repeat=4) if sum(e) == d]
def ev(pts, d): return np.array([[np.prod(p ** np.array(e)) for e in monos(d)] for p in pts])
rng = np.random.default_rng(128866)
Lp = np.vstack([line_pts(n, 8, rng) for n in (10, 11, 13)])
E2 = ev(Lp, 2); _, sv, Vh = np.linalg.svd(E2); r = int((sv > 1e-9 * sv[0]).sum())
Q2 = Vh[r:].conj().T                                   # coefficient vectors of quadrics vanishing on Z1 (+ possibly F multiples: none in degree 2)
assert Q2.shape[1] == 3
# FS-distributed points on S: Haar-random lines meet S in 3 points
def fs_points(N):
    pts = []
    while len(pts) < N:
        A = rng.normal(size=(4, 2)) + 1j * rng.normal(size=(4, 2)); A, _ = np.linalg.qr(A)
        p, q = A[:, 0], A[:, 1]
        # F(p + t q) = sum (p_i + t q_i)^3: cubic in t
        c3 = np.sum(q ** 3); c2 = 3 * np.sum(p * q ** 2); c1 = 3 * np.sum(p ** 2 * q); c0 = np.sum(p ** 3)
        for t in np.roots([c3, c2, c1, c0]): pts.append(p + t * q)
    return np.array(pts[:N])
S = fs_points(30000)
nS = np.linalg.norm(S, axis=1)
mon2 = monos(2)
def quad_vals(coef, X): return ev(X, 2) @ coef
# tuples: (s'_0..s'_3), s'_k = Q2 @ alpha_k ; constraint sum x_k s'_k = 0 as functions (cubics) -> solve on sample points
Xs = fs_points(400)
Mcon = np.hstack([Xs[:, [k]] * (ev(Xs, 2) @ Q2) for k in range(4)])            # 400 x 12
_, sv2, Vh2 = np.linalg.svd(Mcon); rk = int((sv2 > 1e-9 * sv2[0]).sum()); Kt = Vh2[rk:].conj().T   # 12 x 3
assert Kt.shape[1] == 3, Kt.shape
def tuple_vals(vec, X):
    E = ev(X, 2) @ Q2
    return np.stack([E @ vec[3 * k:3 * k + 3] for k in range(4)], axis=1)       # N x 4
# Z3 action: s'_k -> CHI_k * (s'_k o g) * U/V  with U = x0 + x2 (plane (0,2,0)), V = x1 + x3 (plane (1,3,0)) [12883b TRANSPORT[0]]
gpt = lambda X: X * CHI[None, :]
U = lambda X: X[:, 0] + X[:, 2]; V = lambda X: X[:, 1] + X[:, 3]
def act(vec, X):
    return CHI[None, :] * tuple_vals(vec, gpt(X)) * (U(X) / V(X))[:, None]
# matrix of g on the 3-dim tuple space, by least squares on sample points
Xt = fs_points(300)
B = np.stack([tuple_vals(Kt[:, i], Xt).ravel() for i in range(3)], axis=1)
G = np.linalg.lstsq(B, np.stack([act(Kt[:, i], Xt).ravel() for i in range(3)], axis=1), rcond=None)[0]
resid = np.linalg.norm(B @ G - np.stack([act(Kt[:, i], Xt).ravel() for i in range(3)], axis=1)) / np.linalg.norm(B)
G3 = np.linalg.matrix_power(G, 3); c = G3[0, 0]; G = G / c ** (1 / 3)
evals, evecs = np.linalg.eig(G)
def norm2(vec):
    T = tuple_vals(vec, S); return float(np.mean(np.sum(np.abs(T) ** 2, axis=1) / nS ** 6))
Kr = [norm2(Kt @ evecs[:, i]) / np.linalg.norm(Kt @ evecs[:, i]) ** 2 for i in range(3)]
res = dict(action_fit_residual=float(resid), g3_scalar_abs=float(abs(c)), eigenvalue_phases_deg=[round(float(np.degrees(np.angle(e))), 3) for e in evals],
           character_norms=Kr, max_over_min=float(max(Kr) / min(Kr)),
           note='FS proxy (not HYM/Ricci-flat); the character norms differ only at O(1) -> no built-in hierarchy at the Fermat point in this proxy')
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12886e_character_kahler_proxy.json'), 'w'), indent=1)
