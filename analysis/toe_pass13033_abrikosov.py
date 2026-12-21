"""Pass 13033, part 4.  The vortex condensate as a field.  A charged scalar in the lowest Landau level of the three-flux hexagonal torus,
Phi = sum_a c_a psi_a, with a quartic potential: the ground state minimises the Abrikosov parameter beta = <|Phi|^4> / <|Phi|^2>^2.
Minimise beta over c in C^3 (many starts), locate the three zeros of the minimiser, test whether they form an orbit of the clock
translation (x -> x + 1/3) or of another 1/3 translation, and give the family coupling profile |psi_a(z_v)| at the zeros.
Compare with the row configurations psi_b of Pass 13032."""
import json, math, os, itertools
import numpy as np
from scipy.optimize import minimize, least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tau = np.exp(2j * np.pi / 3); n = 72
def modes(x, y, a1=.5, at=.5, N=3, K=6):
    out = []
    for a in range(N):
        s = 0
        for k in range(-K, K + 1):
            m = k + (a + a1) / N; s = s + np.exp(1j * math.pi * N * tau * (m + y) ** 2 + 2j * math.pi * N * (m + y / 2) * x - 2j * math.pi * m * at)
        out.append(s)
    return np.array(out)
g = (np.arange(n) + .5) / n; X, Y = np.meshgrid(g, g, indexing="ij"); P = modes(X, Y)       # 3 x n x n (area element uniform in x,y)
G = np.einsum("axy,bxy->ab", P.conj(), P) / n**2; L = np.linalg.cholesky(G); Li = np.linalg.inv(L)
Q = np.einsum("ab,bxy->axy", Li.conj(), P)                                                      # orthonormalised modes
def beta(v):
    c = v[:3] + 1j * v[3:]; F = np.einsum("a,axy->xy", c, Q); d = np.abs(F) ** 2; return float((d ** 2).mean() / d.mean() ** 2)
rng = np.random.default_rng(0); best = None
for _ in range(40):
    r = minimize(beta, rng.normal(size=6), method="BFGS")
    if best is None or r.fun < best.fun - 1e-10: best = r
c = best.x[:3] + 1j * best.x[3:]; c = c / np.linalg.norm(c)
rows = {f"row psi_{b}": beta(np.r_[np.eye(3)[b].real @ np.eye(3), np.zeros(3)]) for b in range(3)}
# rows use orthonormalised basis vectors; convert psi_b -> coefficients in Q basis
for b in range(3):
    cb = L.conj().T @ np.eye(3)[b]; rows[f"row psi_{b}"] = beta(np.r_[cb.real, cb.imag])
O = dict(beta_min=float(best.fun), beta_rows=rows, beta_triangular_infinite_lattice=1.1596)
print("beta min", round(best.fun, 6), " rows", {k: round(v, 6) for k, v in rows.items()})
cpsi = Li.conj().T @ c          # coefficients on the original psi_a
def Phi(z): return cpsi @ modes(z[0], z[1])
zs = []
for x0, y0 in itertools.product(np.linspace(.03, .97, 9), repeat=2):
    r = least_squares(lambda z: [Phi(z).real, Phi(z).imag], [x0, y0], xtol=1e-14, ftol=1e-14)
    if abs(Phi(r.x)) < 1e-8:
        z = r.x % 1
        if all(np.hypot(*(((z - q) + .5) % 1 - .5)) > 1e-4 for q in zs): zs.append(z)
zs = sorted(zs, key=lambda z: (round(z[1], 4), z[0]))
O["zeros"] = [list(map(float, z)) for z in zs]
diffs = [((zs[i] - zs[0]) + 1e-9) % 1 for i in range(len(zs))]
O["zero_offsets"] = [list(map(lambda t: round(float(t), 5), d)) for d in diffs]
O["profiles_at_zeros"] = [np.round(np.abs(modes(*z)), 5).tolist() for z in zs]
print("zeros", np.round(zs, 4).tolist()); print("offsets from first", O["zero_offsets"]); print("profiles |psi_a| at zeros", O["profiles_at_zeros"])
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13033_abrikosov.json"), "w"), indent=1, default=float)
# alignment at the ground-state vortices: C[a,c] = psi_a(z_c); the sites form an orbit of a 1/3 translation T.  Profile = singular values
# of C; alignment holds if the right singular vectors diagonalise the site translation (so a translation-invariant site mass is diagonal
# in the same basis) -- test by building the site permutation sigma (z_c -> z_c + t) with the gauge phases read off from C.
C = np.array([modes(*z) for z in zs]).T
U_, sv, Vh = np.linalg.svd(C); O["coupling_profile_singular_values"] = (sv / sv.max()).tolist()
t = ((zs[1] - zs[0]) + 1e-12) % 1
perm = [int(np.argmin([np.hypot(*((((zs[c] + t) % 1 - q) + .5) % 1 - .5)) for q in zs])) for c in range(3)]
# flux modes at z + t equal W psi(z) times a gauge phase; find W from C (W C = C[:, perm] D_phase) by least squares over phases
Ct = C[:, perm]
# gauge phases per site: solve min_D || C[:,perm] - W C D || with W unitary: use Procrustes on C D candidates
def resid(ph):
    D = np.diag(np.exp(1j * ph)); M = Ct @ D.conj(); A = M @ np.linalg.pinv(C); u, s, vh = np.linalg.svd(A); W = u @ vh
    return np.linalg.norm(W @ C - M)
from scipy.optimize import minimize as _m
best_ph = min((_m(lambda ph: resid(ph), rng.uniform(0, 6.3, 3), method="Nelder-Mead", options=dict(xatol=1e-12, fatol=1e-14, maxiter=20000)) for _ in range(20)), key=lambda r: r.fun)
O["translation_covariance_residual"] = float(best_ph.fun)
Sig = np.zeros((3, 3), complex)
for c in range(3): Sig[perm[c], c] = np.exp(1j * best_ph.x[c])
Vr = Vh.conj().T
offd = np.abs(Vr.conj().T @ Sig @ Vr - np.diag(np.diag(Vr.conj().T @ Sig @ Vr))).max()
O["site_translation_offdiag_in_singular_basis"] = float(offd)
print("profile (singular values)", np.round(sv / sv.max(), 5), " covariance residual", f"{best_ph.fun:.1e}", " site translation off-diagonal in that basis", f"{offd:.1e}")
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13033_abrikosov.json"), "w"), indent=1, default=float)
