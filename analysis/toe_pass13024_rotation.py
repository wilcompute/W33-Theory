"""Pass 13024, part 1.  Where does the Clifford quadratic phase of Pass 13023 come from?
Hypothesis: from the rotation symmetry of a hexagonal torus (tau = omega) with three flux units.  The three lowest modes psi_a
(Pass 13021 conventions, z = x + tau y) carry the magnetic translations (Delta(27)); a rotation z -> omega z maps the space of modes to
itself up to a gauge phase: psi(Rp) = e^{i lambda(p)} U psi(p).  The gauge-invariant products K_ab(p) = psi_a conj(psi_b) obey
K(Rp) = U K(p) U^+, which is linear in U: solve on random points, then test (i) U unitary, (ii) U normalises the Heisenberg group,
(iii) its order and its action on H27/Z = F3^2 (an element of SL(2,3)), (iv) whether <Delta(27), U, -1> has order 162 and is
conjugate in the Clifford group to G162 = <P, Q, R, D>.  Control: the square torus tau = i has a 90-degree rotation instead."""
import itertools, json, math, os
import numpy as np
from toe_pass13021_flux import vec, ROOT
w = np.exp(2j * np.pi / 3)
P = np.roll(np.eye(3), 1, axis=0); Q = np.diag([1, w, w * w]); D = np.diag([1, w, w]); R = np.eye(3)[[0, 2, 1]]
def solve_U(tau, rot, npts=60, seed=0):
    rng = np.random.default_rng(seed); rows = []
    for _ in range(npts):
        p = rng.random(2); q = rot(p); a = vec(p, tau, 8); b = vec(q, tau, 8)
        Kp = np.outer(a, a.conj()); Kq = np.outer(b, b.conj())
        # U Kp - Kq U = 0  ->  (Kp^T kron I - I kron Kq) vec(U) = 0 (column-major vec)
        rows.append(np.kron(Kp.T, np.eye(3)) - np.kron(np.eye(3), Kq))
    A = np.vstack(rows); _, s, vh = np.linalg.svd(A); U = vh[-1].conj().reshape(3, 3, order="F")
    U = U / np.sqrt(abs(np.linalg.det(U)) ** (2 / 3)); return U, s[-3:] / s[0]
def residual_unitary(U): return float(np.abs(U @ U.conj().T - np.eye(3)).max())
def heis_image(U):
    """U X U^+ and U Z U^+ as Weyl operators: return the F3^2 images (or None)."""
    out = []
    for g in (P, Q):
        h = U @ g @ U.conj().T; hit = None
        for i, j in itertools.product(range(3), range(3)):
            W = np.linalg.matrix_power(P, i) @ np.linalg.matrix_power(Q, j); c = np.trace(W.conj().T @ h) / 3
            if abs(abs(c) - 1) < 1e-6: hit = (i, j)
        out.append(hit)
    return out
def order_mod_phase(U, nmax=24):
    for n in range(1, nmax + 1):
        V = np.linalg.matrix_power(U, n)
        if np.allclose(V, V[0, 0] * np.eye(3), atol=1e-7): return n
    return None
def group_order(gens):
    key = lambda M: tuple(np.round(np.concatenate([M.real, M.imag]).ravel(), 5) + 0.)
    seen = {key(np.eye(3)): np.eye(3)}; fr = [np.eye(3)]
    while fr:
        nx = []
        for M in fr:
            for G in gens:
                N_ = G @ M; k = key(N_)
                if k not in seen:
                    seen[k] = N_; nx.append(N_)
                    if len(seen) > 5000: return None
        fr = nx
    return len(seen)
O = {}
for name, tau, rot in (("hexagonal tau=omega, 60 deg", w, lambda p: np.array([p[0] - p[1], p[0]]) % 1),
                       ("hexagonal tau=omega, 120 deg", w, lambda p: np.array([-p[1], p[0] - p[1]]) % 1),
                       ("square tau=i, 90 deg", 1j, lambda p: np.array([-p[1], p[0]]) % 1)):
    U, sv = solve_U(tau, rot); ph = U[np.unravel_index(np.abs(U).argmax(), U.shape)]; U = U / (ph / abs(ph))
    r = dict(null_singular_values=sv.tolist(), unitary_residual=residual_unitary(U), heisenberg_image=heis_image(U), order_mod_phase=order_mod_phase(U),
             U_abs=np.round(np.abs(U), 4).tolist())
    # make U det-1 scaled to have finite order, then the group with Delta(27) and -R parity
    if r["order_mod_phase"]:
        n = r["order_mod_phase"]; c = np.linalg.matrix_power(U, n)[0, 0]; U1 = U / c ** (1 / n)
        r["group_with_PQ"] = group_order([P, Q, U1]); r["group_with_PQR"] = group_order([P, Q, R, U1])
    O[name] = r; print(name, {k: v for k, v in r.items() if k != "U_abs"}); print("  |U| =", r["U_abs"])
O["G162 reference"] = dict(order=group_order([P, Q, R, D])); print("G162", O["G162 reference"])
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13024_rotation.json"), "w"), indent=1, default=str)
