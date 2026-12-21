"""Pass 13024, part 1b.  Odd flux needs boundary phases for rotation covariance.  Modes with Scherk-Schwarz phases (a1, at):
psi_a = sum_k exp(i pi N tau (m+y)^2 + 2 pi i N (m + y/2) x - 2 pi i m at), m = k + (a + a1)/N.  Scan a1, at in {0, 1/6, ..., 5/6}
and look for a unitary U with K(Rp) = U K(p) U^+ for the 60- and 120-degree rotations of tau = omega."""
import itertools, json, math, os
import numpy as np
import toe_pass13024_rotation as T
from toe_pass13021_flux import ROOT
N = 3; w = T.w
def vec2(p, tau, a1, at, K=8):
    x, y = p; out = []
    for a in range(N):
        s = 0
        for k in range(-K, K + 1):
            m = k + (a + a1) / N; s += np.exp(1j * math.pi * N * tau * (m + y) ** 2 + 2j * math.pi * N * (m + y / 2) * x - 2j * math.pi * m * at)
        out.append(s)
    return np.array(out)
def solve(rot, a1, at, npts=40):
    rng = np.random.default_rng(1); rows = []
    for _ in range(npts):
        p = rng.random(2); A = vec2(p, w, a1, at); B = vec2(rot(p), w, a1, at)
        rows.append(np.kron(np.outer(A, A.conj()).T, np.eye(3)) - np.kron(np.eye(3), np.outer(B, B.conj())))
    _, s, vh = np.linalg.svd(np.vstack(rows)); U = vh[-1].conj().reshape(3, 3, order="F"); U = U / abs(np.linalg.det(U)) ** (1 / 3)
    return U, s[-1] / s[0]
O = {}
rots = {"60": lambda p: np.array([p[0] - p[1], p[0]]) % 1, "120": lambda p: np.array([-p[1], p[0] - p[1]]) % 1}
for a1, at in itertools.product([i / 6 for i in range(6)], repeat=2):
    for rn, rot in rots.items():
        U, r = solve(rot, a1, at)
        if r < 1e-8:
            n = T.order_mod_phase(U); img = T.heis_image(U); c = np.linalg.matrix_power(U, n)[0, 0] if n else 1; U1 = U / c ** (1 / n) if n else U
            ev = np.round(np.angle(np.linalg.eigvals(U1)) / (2 * np.pi / 12)).astype(int) % 12
            g = T.group_order([T.P, T.Q, U1]) if n else None
            O[f"a1={a1:.3f} at={at:.3f} rot={rn}"] = dict(order=n, heis=img, eig_twelfths=sorted(ev.tolist()), group_with_PQ=g)
            print(f"a1={a1:.3f} at={at:.3f} rot={rn}: order {n}, Heisenberg image {img}, eigenphases (x 2pi/12) {sorted(ev.tolist())}, |<P,Q,U>| = {g}")
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13024_ss.json"), "w"), indent=1, default=str)
