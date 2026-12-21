"""Pass 13034.
(2) Is the hexagonal shape a minimum?  One-loop Casimir energy on T^2 (fixed area) of a massless field in 4+2 dimensions is
    V(tau) = -(N_B - N_F) c E_chi(tau, s), E_chi = sum_{(m,n) != 0} chi(m,n) (Im tau)^s / |m + n tau|^(2s), s = 3 (six dimensions).
    Evaluate E for periodic (chi = 1) and antiperiodic (chi = (-1)^(m+n), (-1)^m, (-1)^n) fields on a grid of the fundamental domain:
    where are the extrema, and is omega a minimum or maximum?
(3) Vortex basis versus clock basis: the ground-state vortex translation t = (2/3, 1/3) (Pass 13033) and the 120-degree rotation, both
    acting on the three-flux modes (boundary phases 1/2,1/2): do they commute up to a phase (common eigenbasis = the G162 clock basis)?"""
import json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
# (2)
def E(tau, chi, s=3, R=40):
    m, n = np.meshgrid(np.arange(-R, R + 1), np.arange(-R, R + 1), indexing="ij"); z = m + n * tau; mask = (m != 0) | (n != 0)
    w = {"periodic": np.ones_like(m), "anti_both": (-1.0) ** (m + n), "anti_m": (-1.0) ** m, "anti_n": (-1.0) ** n}[chi]
    return float(np.sum(w[mask] * tau.imag ** s / np.abs(z[mask]) ** (2 * s)))
w = np.exp(2j * np.pi / 3)
grid = [complex(x, y) for x in np.linspace(-.5, .5, 41) for y in np.linspace(.75, 2.0, 51) if abs(complex(x, y)) >= 1 - 1e-12]
res = {}
for chi in ("periodic", "anti_both", "anti_m", "anti_n"):
    vals = [(E(t, chi), t) for t in grid]; lo = min(vals, key=lambda v: v[0]); hi = max(vals, key=lambda v: v[0])
    # hexagonal points: omega and -omega^2 (= omega + 1) are equivalent; i for comparison
    res[chi] = dict(E_omega=E(w + 1, chi) if chi == "periodic" else E(-np.conj(w), chi), E_i=E(1j, chi), grid_min=[lo[0], [lo[1].real, lo[1].imag]], grid_max=[hi[0], [hi[1].real, hi[1].imag]])
    print(f"(2) {chi:10s} E(omega)={res[chi]['E_omega']:.6f}  E(i)={res[chi]['E_i']:.6f}  grid min {lo[0]:.6f} at {np.round(lo[1], 3)}  grid max {hi[0]:.6f} at {np.round(hi[1], 3)}")
O["casimir"] = res
# (3)
def modes(p, tau=w, a1=.5, at=.5, N=3, K=7):
    x, y = p; out = []
    for a in range(N):
        s_ = 0
        for k in range(-K, K + 1):
            mm = k + (a + a1) / N; s_ += np.exp(1j * math.pi * N * tau * (mm + y) ** 2 + 2j * math.pi * N * (mm + y / 2) * x - 2j * math.pi * mm * at)
        out.append(s_)
    return np.array(out)
def solve(f, npts=60):
    rng = np.random.default_rng(1); rows = []
    for _ in range(npts):
        p = rng.random(2); A = modes(p); B = modes(f(p))
        rows.append(np.kron(np.outer(A, A.conj()).T, np.eye(3)) - np.kron(np.eye(3), np.outer(B, B.conj())))
    _, s, vh = np.linalg.svd(np.vstack(rows)); U = vh[-1].conj().reshape(3, 3, order="F"); return U / abs(np.linalg.det(U)) ** (1 / 3), s[-1] / s[0]
Wt, r1 = solve(lambda p: (p + np.array([2 / 3, 1 / 3])) % 1)
Wc, r3 = solve(lambda p: (p + np.array([1 / 3, 0])) % 1)
R120, r2 = solve(lambda p: np.array([-p[1], p[0] - p[1]]) % 1)
def comm_phase(A, B):
    Cm = A @ B @ np.linalg.inv(A) @ np.linalg.inv(B); c = Cm[0, 0]; return float(np.abs(Cm - c * np.eye(3)).max()), complex(np.round(c / abs(c), 6))
O["vortex_translation_vs_rotation"] = comm_phase(Wt, R120); O["x_translation_vs_rotation"] = comm_phase(Wc, R120); O["solve_residuals"] = [float(r1), float(r2), float(r3)]
print("(3) vortex translation (2/3,1/3) vs 120-degree rotation: deviation from a scalar commutator", f"{O['vortex_translation_vs_rotation'][0]:.1e}",
      "| x-translation (1/3,0) vs rotation:", f"{O['x_translation_vs_rotation'][0]:.1e}", " solve residuals", np.round(O["solve_residuals"], 16))
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13034.json"), "w"), indent=1, default=str)
