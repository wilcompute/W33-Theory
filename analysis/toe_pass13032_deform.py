"""Pass 13032, parts 3-4.
(3) Away from the hexagonal torus.  tau = omega (1 + eps): the 60-degree rotation is no longer an isometry.  Measure the best
    approximate rotation on the three flux modes (boundary phases 1/2,1/2): the smallest singular value of the linear system of Pass
    13024 (relative), and the defect |U U^+ - 1| of the best solution.  The 180-degree rotation stays exact for every tau (control).
    The breaking enters the lepton delta term linearly; the data allow delta/|eps| < 2e-3 (Pass 13022).
(4) Vortex sites.  The zeros of a flux-3 mode psi_b form an orbit of the clock translation; partners trapped there couple with profile
    |psi_a(z_v)|, which vanishes for a = b: list |psi_a| at the zeros of each psi_b."""
import json, math, os
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def modes(p, tau, a1=.5, at=.5, N=3, K=7):
    x, y = p; out = []
    for a in range(N):
        s = 0
        for k in range(-K, K + 1):
            m = k + (a + a1) / N; s += np.exp(1j * math.pi * N * tau * (m + y) ** 2 + 2j * math.pi * N * (m + y / 2) * x - 2j * math.pi * m * at)
        out.append(s)
    return np.array(out)
def solve(tau, rot, npts=60):
    rng = np.random.default_rng(1); rows = []
    for _ in range(npts):
        p = rng.random(2); A = modes(p, tau); B = modes(rot(p), tau)
        rows.append(np.kron(np.outer(A, A.conj()).T, np.eye(3)) - np.kron(np.eye(3), np.outer(B, B.conj())))
    M = np.vstack(rows); _, s, vh = np.linalg.svd(M); U = vh[-1].conj().reshape(3, 3, order="F"); U = U / abs(np.linalg.det(U)) ** (1 / 3)
    return float(s[-1] / s[0]), float(np.abs(U @ U.conj().T - np.eye(3)).max())
w = np.exp(2j * np.pi / 3); O = {"deform": []}
r60 = lambda p: np.array([p[0] - p[1], p[0]]) % 1; r180 = lambda p: (-p) % 1
for eps in (0, 1e-4, 1e-3, 1e-2, 3e-2, 1e-1):
    tau = w * (1 + eps); a = solve(tau, r60); b = solve(tau, r180)
    O["deform"].append(dict(eps=eps, rot60_residual=a[0], rot60_unitarity_defect=a[1], rot180_residual=b[0])); print(f"(3) eps={eps:7.0e}  60-deg residual {a[0]:.2e}  defect {a[1]:.2e}  | 180-deg residual {b[0]:.2e}")
# (4) zeros of psi_b
tau = w; vort = {}
for b in range(3):
    zs = []
    for x0 in np.linspace(.05, .95, 7):
        for y0 in np.linspace(.05, .95, 7):
            r = least_squares(lambda v: [modes(v, tau)[b].real, modes(v, tau)[b].imag], [x0, y0], xtol=1e-14, ftol=1e-14)
            if abs(modes(r.x, tau)[b]) < 1e-9:
                z = tuple(np.round(r.x % 1, 6))
                if all(np.hypot(*(((np.array(z) - np.array(q)) + .5) % 1 - .5)) > 1e-4 for q in zs): zs.append(z)
    prof = [np.round(np.abs(modes(np.array(z), tau)), 4).tolist() for z in zs]
    dx = sorted(set(np.round([(zs[i][0] - zs[0][0]) % 1 for i in range(len(zs))], 4).tolist()))
    vort[b] = dict(zeros=zs, x_offsets=dx, same_y=len(set(np.round([z[1] for z in zs], 4))) == 1, profiles=prof)
    print(f"(4) zeros of psi_{b}: {len(zs)} at {zs}; x offsets {dx}; profiles |psi_a| {prof[0] if prof else None}")
O["vortices"] = vort
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13032_deform.json"), "w"), indent=1, default=str)
