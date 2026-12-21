"""Pass 13025, part 1.  The combined background: hexagonal torus with twelve flux units.
Modes psi_n, n mod 12 (Pass 13021 conventions with N = 12 and boundary phases (a1, at)); magnetic translations X (n -> n+1), Z (phase
e^{2 pi i n/12}).  Parallel track (3ddf83d59): u = -X^6, v = -Z^6 (half periods), K = u + v + uv has eigenvalue +3 on three states and -1
on nine; equal weights need an isometry permuting the three half periods.  Qutrit factor: X^4, Z^4 (Pass 13024: G162).
Find the 60- and 120-degree rotations U on the twelve modes (gauge-invariant solve), then test: U u U^+, U v U^+ in {u, v, uv} up to
phase; [U, K] = 0; U normalises <X^4, Z^4>; and the joint eigenspaces (K = +3) x (qutrit)."""
import itertools, json, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
N = 12; w = np.exp(2j * np.pi / 3)
def vec(p, tau, a1, at, K=6):
    x, y = p; out = []
    for a in range(N):
        s = 0
        for k in range(-K, K + 1):
            m = k + (a + a1) / N; s += np.exp(1j * math.pi * N * tau * (m + y) ** 2 + 2j * math.pi * N * (m + y / 2) * x - 2j * math.pi * m * at)
        out.append(s)
    return np.array(out)
def solve(rot, tau, a1, at, npts=60):
    rng = np.random.default_rng(1); rows = []
    for _ in range(npts):
        p = rng.random(2); A = vec(p, tau, a1, at); B = vec(rot(p), tau, a1, at)
        rows.append(np.kron(np.outer(A, A.conj()).T, np.eye(N)) - np.kron(np.eye(N), np.outer(B, B.conj())))
    _, s, vh = np.linalg.svd(np.vstack(rows)); U = vh[-1].conj().reshape(N, N, order="F"); U = U / abs(np.linalg.det(U)) ** (1 / N)
    return U, s[-1] / s[0], s[-2] / s[0]
X = np.roll(np.eye(N), 1, axis=0); Z = np.diag(np.exp(2j * np.pi * np.arange(N) / N))
u = -np.linalg.matrix_power(X, 6); v = -np.linalg.matrix_power(Z, 6); K = u + v + u @ v
def prop(A, B):
    c = np.vdot(B.ravel(), A.ravel()) / np.vdot(B.ravel(), B.ravel()); return abs(c) > 1e-6 and np.allclose(A, c * B, atol=1e-6)
tau = np.exp(2j * np.pi / 3); rots = {"60": lambda p: np.array([p[0] - p[1], p[0]]) % 1, "120": lambda p: np.array([-p[1], p[0] - p[1]]) % 1}
O = {"K_spectrum": sorted(np.round(np.linalg.eigvals(K).real, 6).tolist())}
for a1, at in itertools.product((0, .5), repeat=2):
    for rn, rot in rots.items():
        U, r, r2 = solve(rot, tau, a1, at)
        if r > 1e-8: continue
        unit = bool(np.allclose(U @ U.conj().T, np.eye(N), atol=1e-6))
        maps = {nm: next((t for t, T in (("u", u), ("v", v), ("uv", u @ v)) if prop(U @ M @ U.conj().T, T)), None) for nm, M in (("u", u), ("v", v))}
        comm = float(np.abs(U @ K - K @ U).max())
        X4, Z4 = np.linalg.matrix_power(X, 4), np.linalg.matrix_power(Z, 4)
        normalises = all(any(prop(U @ M @ U.conj().T, np.linalg.matrix_power(X4, i) @ np.linalg.matrix_power(Z4, j) @ np.linalg.matrix_power(u, k) @ np.linalg.matrix_power(v, l)) for i in range(3) for j in range(3) for k in range(2) for l in range(2)) for M in (X4, Z4))
        key = f"a1={a1} at={at} rot={rn}"; O[key] = dict(unitary=unit, second_singular=r2, half_periods=maps, commutator_with_K=comm, normalises_qutrit_x_halfperiods=normalises)
        print(key, O[key], flush=True)
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13025_flux12.json"), "w"), indent=1, default=str)
