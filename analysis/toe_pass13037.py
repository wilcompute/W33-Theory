"""Pass 13037.
(a) Flux condition for a 3:-1 twirl on one charged field: half-period magnetic translations exist only for even flux M; they commute iff
    4 | M (then the twirl has spectrum 3, -1, -1, -1 on each 4-block) and anticommute for M = 2 mod 4 (Pauli; any Hermitian phased twirl
    has eigenvalues +-sqrt3).  With the qutrit families (3 | M) the smallest flux is 12.
(b) Twelve-flux hexagonal torus (Pass 13025 conventions): split K = -1 (nine states) under the group <U120, X^4, Z^4>.  Is there a
    triplet carrying the same representation as the K = +3 triplet (the families' G162)?  Compare traces of group words.
(c) Schur: a flat holonomy commuting with SU(3)_c x SU(2)_L x U(1)_Y acts on the irreducible D by one phase, so D cannot carry three
    characters through gauge holonomy; in SU(3) the Klein four diag(+-1) IS cycled by an inner 3-cycle (unlike SU(2)xSU(2)xU(1)).
(d) Orbifold check: eigenvalues of the 120-degree rotation on the three families (flux 3, phases (1/2,1/2)); a T^2/Z3 orbifold would keep
    one eigenspace only.  Minimal neutral fermion content for a hexagonal minimum (curvatures from Pass 13036)."""
import itertools, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
w = np.exp(2j * np.pi / 3)

def XZ(N):
    X = np.roll(np.eye(N), 1, axis=0); Z = np.diag(np.exp(2j * np.pi * np.arange(N) / N)); return X, Z
# (a)
tab = {}
for M in range(2, 25, 2):
    X, Z = XZ(M); u = np.linalg.matrix_power(X, M // 2); v = np.linalg.matrix_power(Z, M // 2)
    comm = complex(np.round((u @ v @ np.linalg.inv(u) @ np.linalg.inv(v))[0, 0], 9))
    uv = u @ v
    if abs(comm - 1) < 1e-9:
        K = u + v + uv; kind = "commute"
    else:
        uv = 1j * uv  # Hermitian for anticommuting involutions
        K = u + v + uv; kind = "anticommute"
    ev = sorted(set(np.round(np.linalg.eigvalsh((K + K.conj().T) / 2), 6)))
    tab[M] = dict(kind=kind, twirl_eigenvalues=[float(e) for e in ev], qutrit_too=(M % 3 == 0))
    print(f"(a) M={M:2d}: half periods {kind:11s} twirl eigenvalues {ev}  {'qutrit families also' if M % 3 == 0 else ''}")
O["flux_condition"] = tab

# (b) twelve-flux torus
N = 12
def vec(p, tau=w, a1=0.0, at=0.0, K_=6):
    x, y = p; out = []
    for a in range(N):
        s = 0
        for k in range(-K_, K_ + 1):
            m = k + (a + a1) / N; s += np.exp(1j * math.pi * N * tau * (m + y) ** 2 + 2j * math.pi * N * (m + y / 2) * x - 2j * math.pi * m * at)
        out.append(s)
    return np.array(out)
def solve(f, npts=70):
    rng = np.random.default_rng(1); rows = []
    for _ in range(npts):
        p = rng.random(2); A = vec(p); B = vec(f(p))
        rows.append(np.kron(np.outer(A, A.conj()).T, np.eye(N)) - np.kron(np.eye(N), np.outer(B, B.conj())))
    _, s, vh = np.linalg.svd(np.vstack(rows)); U = vh[-1].conj().reshape(N, N, order="F"); return U / abs(np.linalg.det(U)) ** (1 / N), float(s[-1] / s[0])
U, res = solve(lambda p: np.array([-p[1], p[0] - p[1]]) % 1)
X, Z = XZ(N); u = -np.linalg.matrix_power(X, 6); v = -np.linalg.matrix_power(Z, 6); K = u + v + u @ v
X4, Z4 = np.linalg.matrix_power(X, 4), np.linalg.matrix_power(Z, 4)
print(f"(b) rotation solve residual {res:.1e}; [U,K] = {np.abs(U @ K - K @ U).max():.1e}")
ev, V = np.linalg.eigh((K + K.conj().T) / 2)
E3 = V[:, ev > 1]; E9 = V[:, ev < 0]
def restrict(A, B): return B.conj().T @ A @ B
gens9 = [restrict(G, E9) for G in (U, X4, Z4)]
# commutant of the group on E9
d = 9; rows = [np.kron(np.eye(d), G) - np.kron(G.T, np.eye(d)) for G in gens9]
_, s, vh = np.linalg.svd(np.vstack(rows)); null = vh[s.size - np.sum(s < 1e-9):] if np.sum(s < 1e-9) else vh[-0:]
ncomm = int(np.sum(s < 1e-8)); print("(b) commutant dimension on the K=-1 space:", ncomm)
Cs = [vh[-k - 1].conj().reshape(d, d, order="F") for k in range(ncomm)]
rng = np.random.default_rng(3); C = sum(rng.normal() * c for c in Cs); C = (C + C.conj().T) / 2
cev, cV = np.linalg.eigh(C)
blocks = []; i = 0
while i < d:
    j = i
    while j < d and abs(cev[j] - cev[i]) < 1e-6: j += 1
    blocks.append(E9 @ cV[:, i:j]); i = j
words = {"U": U, "U2": U @ U, "UX4": U @ X4, "UZ4": U @ Z4, "UX4Z4": U @ X4 @ Z4, "X4": X4, "Z4": Z4}
def traces(B): return {k: complex(np.round(np.trace(restrict(A, B)), 6)) for k, A in words.items()}
t3 = traces(E3); O["twelve_flux"] = dict(rotation_residual=res, commutant_dim=ncomm, K_plus3=str(t3), K_minus1_blocks=[])
print("(b) K=+3 triplet traces:", t3)
match = []
for B in blocks:
    tb = traces(B); same = all(abs(tb[k] - t3[k]) < 1e-5 for k in t3); match.append(same)
    # equivalence up to an overall phase of U (projective): compare |tr| too
    same_abs = all(abs(abs(tb[k]) - abs(t3[k])) < 1e-5 for k in t3)
    O["twelve_flux"]["K_minus1_blocks"].append(dict(dim=B.shape[1], traces=str(tb), same_as_plus3=same, same_up_to_phase=same_abs))
    print(f"(b) K=-1 block dim {B.shape[1]}: traces {tb}  same as +3: {same}  up to phase: {same_abs}")

# (c) SU(3) Klein four cycled by a 3-cycle; SU(2)xSU(2)xU(1) torus automorphisms (colour-preserving) have no element of order 3
W1 = np.diag([-1, -1, 1]); W2 = np.diag([1, -1, -1]); P = np.roll(np.eye(3), 1, axis=0)
cyc = [np.allclose(P @ W1 @ P.T, A) for A in (W2, W1 @ W2)] + [np.allclose(P @ W2 @ P.T, W1 @ W2), np.allclose(P @ (W1 @ W2) @ P.T, W1)]
chars = [((1 - W1[k, k]) // 2, (1 - W2[k, k]) // 2) for k in range(3)]
O["su3_klein"] = dict(det_P=float(np.linalg.det(P)), conjugations=[bool(c) for c in cyc], characters_on_3=chars)
print("(c) SU(3): det P =", round(np.linalg.det(P)), "conjugation checks", cyc, "characters on the 3:", chars)
# automorphisms of the LR torus (theta_BL, theta_L, theta_R) that preserve the root system of SU(2)_L x SU(2)_R and fix colour:
# sign flips of theta_L, theta_R, swap L<->R, and B-L -> -(B-L): the group is (Z2)^3 x| Z2 of order 16, no element of order 3
gens = [np.diag([1, -1, 1]), np.diag([1, 1, -1]), np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]]), np.diag([-1, 1, 1])]
G = {tuple(np.eye(3, dtype=int).flatten())}; frontier = [np.eye(3, dtype=int)]
while frontier:
    a = frontier.pop()
    for g in gens:
        b = (g @ a).astype(int); t = tuple(b.flatten())
        if t not in G: G.add(t); frontier.append(b)
orders = sorted({min(k for k in range(1, 13) if np.allclose(np.linalg.matrix_power(np.array(t).reshape(3, 3), k), np.eye(3))) for t in G})
O["lr_torus_automorphisms"] = dict(order=len(G), element_orders=orders)
print("(c) LR torus automorphism group order", len(G), "element orders", orders)

# (d) rotation on the families (flux 3, phases 1/2,1/2)
def vec3(p, tau=w, a1=.5, at=.5, K_=7):
    x, y = p; out = []
    for a in range(3):
        s = 0
        for k in range(-K_, K_ + 1):
            m = k + (a + a1) / 3; s += np.exp(1j * math.pi * 3 * tau * (m + y) ** 2 + 2j * math.pi * 3 * (m + y / 2) * x - 2j * math.pi * m * at)
        out.append(s)
    return np.array(out)
rng = np.random.default_rng(2); rows = []
for _ in range(60):
    p = rng.random(2); A = vec3(p); B = vec3(np.array([-p[1], p[0] - p[1]]) % 1)
    rows.append(np.kron(np.outer(A, A.conj()).T, np.eye(3)) - np.kron(np.eye(3), np.outer(B, B.conj())))
_, s, vh = np.linalg.svd(np.vstack(rows)); R3 = vh[-1].conj().reshape(3, 3, order="F"); R3 /= abs(np.linalg.det(R3)) ** (1 / 3)
ph = np.angle(np.linalg.eigvals(R3)); rel = sorted(np.round(((ph - ph[0]) / (2 * np.pi / 3)) % 3, 4))
O["family_rotation_relative_phases"] = [float(x) for x in rel]
print("(d) rotation eigenphases on the families relative to the first, in units of 2pi/3:", rel)
kp, k3 = 8.283, -3.681; bos = 15.7; bos_sig = 17.4; per_weyl = 4.0
O["minimal_fermions"] = dict(periodic_weyl_needed=math.ceil(bos / per_weyl), with_Sigma=math.ceil(bos_sig / per_weyl))
print("(d) periodic neutral Weyl fermions needed for a minimum:", O["minimal_fermions"])
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13037.json"), "w"), indent=1, default=str)
