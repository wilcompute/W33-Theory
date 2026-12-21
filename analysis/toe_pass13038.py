"""Pass 13038.
(1) Symmetric connector between the triplets on the twelve-flux torus.  A neutral background profile f(x,y) = sum of plane waves with
    momenta p = 3 q, q in the first (shortest) level of the hexagonal dual lattice, is invariant under the one-third translations (so it
    commutes with X^4, Z^4), rotation invariant, and carries nontrivial half-period classes.  Its matrix O_ab = <psi_a| f |psi_b> on the
    lowest Landau level is computed by direct integration.  By Schur it can only connect the K = +3 triplet to the matching K = -1
    triplet A (Pass 13037).  Check: P3 O P3, P_A O P3, P_B O P3, P_C O P3.
(2) Supersymmetric shape count: 6D (1,0) multiplets with gauge Wilson-line characters g and a Scherk-Schwarz R twist r = Z3 (1,1)
    (rotation invariant).  Curvature of V at omega per multiplet, V = -sum_bosons E + sum_fermions E, using k_p, k_3 from Pass 13036.
(3) Flux along an SO(10) Cartan cannot give three chiral 16s: the 16 weights sum to zero, so F.w takes both signs.
(4) Family SU(3) in E8 > E6 x SU(3) with the Klein-four lines diag(-1,-1,1), diag(1,-1,-1): characters on the 3 and on the 8."""
import itertools, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
w = np.exp(2j * np.pi / 3); N = 12
def vec(x, y, tau=w, K_=6):
    out = []
    for a in range(N):
        s = 0
        for k in range(-K_, K_ + 1):
            m = k + a / N; s = s + np.exp(1j * math.pi * N * tau * (m + y) ** 2 + 2j * math.pi * N * (m + y / 2) * x)
        out.append(s)
    return np.array(out)
def solve(f, npts=70):
    rng = np.random.default_rng(1); rows = []
    for _ in range(npts):
        p = rng.random(2); A = vec(*p); B = vec(*(f(p)))
        rows.append(np.kron(np.outer(A, A.conj()).T, np.eye(N)) - np.kron(np.eye(N), np.outer(B, B.conj())))
    _, s, vh = np.linalg.svd(np.vstack(rows)); U = vh[-1].conj().reshape(N, N, order="F"); return U / abs(np.linalg.det(U)) ** (1 / N)
U = solve(lambda p: np.array([-p[1], p[0] - p[1]]) % 1)
X = np.roll(np.eye(N), 1, axis=0); Z = np.diag(np.exp(2j * np.pi * np.arange(N) / N))
u = -np.linalg.matrix_power(X, 6); v = -np.linalg.matrix_power(Z, 6); K = u + v + u @ v
X4, Z4 = np.linalg.matrix_power(X, 4), np.linalg.matrix_power(Z, 4)
ev, V = np.linalg.eigh((K + K.conj().T) / 2); E3 = V[:, ev > 1]; E9 = V[:, ev < 0]
# split E9 into the three triplets (commutant of <U, X4, Z4>) and identify A by traces
g9 = [E9.conj().T @ G @ E9 for G in (U, X4, Z4)]
rows = [np.kron(np.eye(9), G) - np.kron(G.T, np.eye(9)) for G in g9]
_, s, vh = np.linalg.svd(np.vstack(rows)); nc = int(np.sum(s < 1e-8))
rng = np.random.default_rng(3); C = sum(rng.normal() * vh[-k - 1].conj().reshape(9, 9, order="F") for k in range(nc)); C = (C + C.conj().T) / 2
cev, cV = np.linalg.eigh(C); blocks = [E9 @ cV[:, 3 * i:3 * i + 3] for i in range(3)]
tr = lambda A, B: np.trace(B.conj().T @ A @ B)
labels = []
for B in blocks: labels.append("A" if abs(tr(U, B) - tr(U, E3)) < 1e-6 and abs(tr(U @ X4 @ Z4, B) - tr(U @ X4 @ Z4, E3)) < 1e-6 else "B/C")
print("(1) triplet labels:", labels, " commutant dim", nc)
# lattice metric in (x,y): z = x + tau y; dual momenta p = (p1,p2) for e^{2 pi i (p1 x + p2 y)}; |k|^2 ~ |p1 tau - p2|^2 / (Im tau)^2
qs = [(a, b) for a in range(-2, 3) for b in range(-2, 3) if (a, b) != (0, 0)]
L = {q: abs(q[0] * w - q[1]) for q in qs}; lmin = min(L.values()); first = [q for q in qs if abs(L[q] - lmin) < 1e-9]
print("(1) first dual level:", first)
G = 96; xs = (np.arange(G) + 0.5) / G
Xg, Yg = np.meshgrid(xs, xs, indexing="ij")
Psi = vec(Xg, Yg)                       # shape (12, G, G)
gram = np.einsum("aij,bij->ab", Psi.conj(), Psi) / G ** 2
nrm = np.sqrt(np.real(np.diag(gram))); Psi = Psi / nrm[:, None, None]; gram = gram / np.outer(nrm, nrm)
O["gram_offdiag"] = float(np.abs(gram - np.eye(N)).max()); print("(1) Gram off-diagonal", f"{O['gram_offdiag']:.1e}")
def Omat(mult, cls_filter=None):
    f = np.zeros_like(Xg, dtype=complex)
    for q in first:
        p = (mult * q[0], mult * q[1]); f += np.exp(2j * np.pi * (p[0] * Xg + p[1] * Yg))
    return np.einsum("aij,ij,bij->ab", Psi, f, Psi.conj()) / G ** 2   # M_ab = int psi_a f conj(psi_b): U M U^+ = M
res = {}
for mult in (1, 2, 3):
    Om = Omat(mult); sc = np.abs(Om).max()
    c = dict(scale=float(sc), comm_U=float(np.abs(Om @ U - U @ Om).max() / sc), comm_X4=float(np.abs(Om @ X4 - X4 @ Om).max() / sc),
             comm_Z4=float(np.abs(Om @ Z4 - Z4 @ Om).max() / sc), P3P3=float(np.linalg.norm(E3.conj().T @ Om @ E3) / sc))
    for lab, B in zip(labels, blocks): c.setdefault("to_" + lab, []).append(float(np.linalg.norm(B.conj().T @ Om @ E3) / sc))
    res[mult] = c
    print(f"(1) p = {mult} x first level: |O| {sc:.2e}; [O,U] {c['comm_U']:.1e} [O,X4] {c['comm_X4']:.1e} [O,Z4] {c['comm_Z4']:.1e};"
          f" +3->+3 {c['P3P3']:.2e}; +3->A {c.get('to_A')}; +3->B,C {c.get('to_B/C')}")
O["connector"] = res; O["triplet_labels"] = labels

# (2) supersymmetric shape count: per-multiplet curvature in units of (k_p - k_3)
kp, k3 = 8.283, -3.681; d = kp - k3
mult = {  # (boson dof periodic-in-R, boson dof R-twisted, fermion dof periodic, fermion dof R-twisted)
    "gravity (g, B+ ; gravitino)": (12, 0, 0, 12), "tensor (B-, phi ; chi)": (4, 0, 0, 4),
    "vector, gauge-neutral (A ; lambda)": (4, 0, 0, 4), "hyper, gauge-neutral (4 scalars ; psi)": (0, 4, 4, 0)}
def curv(bp, bt, fp, ft, gk=kp): return -(bp * kp + bt * k3) + (fp * kp + ft * k3)
tab = {k: curv(*v) / d for k, v in mult.items()}
# 45 with the Z3 B-L line and R twist omega: bosons characters g in {1 (15), w (15), wb (15)}, gauginos g*w -> {w, wb, 1}: identical sums
Ek = {0: kp, 1: k3, 2: k3}
bos45 = 15 * Ek[0] + 15 * Ek[1] + 15 * Ek[2]; fer45 = 15 * Ek[1] + 15 * Ek[2] + 15 * Ek[0]
tab["45 vector multiplet with Z3 B-L line"] = 4 * (-bos45 + fer45) / d
O["susy_shape"] = dict(units="k_p - k_3 = %.3f" % d, per_multiplet=tab,
                       rule="curvature ~ 4 (H_0 - T - V_0 - 3); omega is a minimum iff H_0 > T + V_0 + 3")
print("(2) curvature per multiplet in units of (k_p - k_3):", {k: round(v, 3) for k, v in tab.items()})

# (3) SO(10) Cartan flux and the 16
W16 = [np.array(s) / 2 for s in itertools.product((1, -1), repeat=5) if np.prod(s) > 0]
O["sum_16_weights"] = np.sum(W16, axis=0).tolist()
rng = np.random.default_rng(5); both = all(min(Wt @ F for Wt in W16) < 0 < max(Wt @ F for Wt in W16) for F in rng.normal(size=(2000, 5)))
O["random_cartan_flux_has_both_signs"] = bool(both)
print("(3) sum of the 16 weights", O["sum_16_weights"], "; every random Cartan flux gives both chiralities:", both)

# (4) family SU(3) Klein lines
W1 = np.diag([-1, -1, 1]); W2 = np.diag([1, -1, -1])
c3 = [((1 - W1[k, k]) // 2, (1 - W2[k, k]) // 2) for k in range(3)]
c8 = {}
for i in range(3):
    for j in range(3):
        if i != j:
            ch = ((c3[i][0] + c3[j][0]) % 2, (c3[i][1] + c3[j][1]) % 2); c8[str(ch)] = c8.get(str(ch), 0) + 1
c8["(0, 0)"] = 2
O["e8_family_su3"] = dict(characters_3=[list(map(int, c)) for c in c3], characters_8=c8)
print("(4) family SU(3) Klein lines: 3 ->", c3, " 8 ->", c8)
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13038.json"), "w"), indent=1, default=str)

# (1b) scan rotation orbits of momenta p = 3 q with q in a nontrivial class mod 2 (any length): which connect +3 -> A?
def orbit_of(q):
    out = [q]
    for _ in range(5):
        a, b = out[-1]; out.append((b, -a - b)) if len(out) % 2 else out.append((-out[-1][0], -out[-1][1]))
    return sorted(set(out))
def rot(q): return (q[1], -q[0] - q[1])
seen = set(); scan = []
cands = sorted({(a, b) for a in range(-4, 5) for b in range(-4, 5) if (a, b) != (0, 0)}, key=lambda q: abs(q[0] * w - q[1]))
for q in cands:
    if q in seen: continue
    orb = [q]
    for _ in range(5): orb.append(rot(orb[-1]))
    orb = sorted(set(orb + [(-a, -b) for a, b in orb])); seen |= set(orb)
    cls = (q[0] % 2, q[1] % 2)
    f = sum(np.exp(2j * np.pi * (3 * a * Xg + 3 * b * Yg)) for a, b in orb)
    Mq = np.einsum("aij,ij,bij->ab", Psi, f, Psi.conj()) / G ** 2
    toA = float(np.linalg.norm(blocks[labels.index("A")].conj().T @ Mq @ E3)); to3 = float(np.linalg.norm(E3.conj().T @ Mq @ E3))
    scan.append(dict(q=list(q), orbit_size=len(orb), cls=list(cls), length=float(abs(q[0] * w - q[1])), to_A=toA, to_plus3=to3))
    print(f"(1b) q={q} |q|={abs(q[0]*w-q[1]):.3f} class {cls} orbit {len(orb)}: +3->A {toA:.3e}  +3->+3 {to3:.3e}")
    if len(scan) >= 8: break
O["connector_scan"] = scan
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13038.json"), "w"), indent=1, default=str)

# (1c) parity (180-degree rotation) on the triplets, and parity-odd rotation-invariant profiles
Pm = solve(lambda p: (-p) % 1)
par = {}
for name, B in [("plus3", E3)] + [(lab, Bk) for lab, Bk in zip(labels, blocks)]:
    ev_ = np.linalg.eigvals(B.conj().T @ Pm @ B); par.setdefault(name, []).append(sorted(np.round(np.angle(ev_) / np.pi, 4).tolist()))
# fix the overall phase of Pm by requiring Pm^2 = 1 on the space
ph = np.linalg.eigvals(Pm @ Pm)[0]; Pm = Pm / np.sqrt(ph)
par = {name: sorted(np.round(np.linalg.eigvals(B.conj().T @ Pm @ B).real, 6).tolist()) for name, B in [("plus3", E3)] + list(zip(labels, blocks))}
print("(1c) parity eigenvalues:", par)
odd = []
for q in [(1, 0), (1, 1), (2, 1), (3, 0)]:
    orb3 = [q, rot(q), rot(rot(q))]
    f = sum(np.exp(2j * np.pi * (3 * a * Xg + 3 * b * Yg)) - np.exp(-2j * np.pi * (3 * a * Xg + 3 * b * Yg)) for a, b in orb3)
    Mq = np.einsum("aij,ij,bij->ab", Psi, f, Psi.conj()) / G ** 2
    toA = float(np.linalg.norm(blocks[labels.index("A")].conj().T @ Mq @ E3)); toBC = [float(np.linalg.norm(Bk.conj().T @ Mq @ E3)) for lab, Bk in zip(labels, blocks) if lab != "A"]
    cU = float(np.abs(Mq @ U - U @ Mq).max()); cX = float(np.abs(Mq @ X4 - X4 @ Mq).max())
    odd.append(dict(q=list(q), to_A=toA, to_BC=toBC, comm_U=cU, comm_X4=cX))
    print(f"(1c) odd profile 3x{q}: +3->A {toA:.3e}  +3->B,C {np.round(toBC, 15)}  [M,U] {cU:.1e} [M,X4] {cX:.1e}")
O["parity"] = par; O["odd_connector"] = odd
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13038.json"), "w"), indent=1, default=str)
q = (1, 0); orb3 = [q, rot(q), rot(rot(q))]
f = sum(np.exp(2j * np.pi * (3 * a * Xg + 3 * b * Yg)) - np.exp(-2j * np.pi * (3 * a * Xg + 3 * b * Yg)) for a, b in orb3)
Mq = np.einsum("aij,ij,bij->ab", Psi, f, Psi.conj()) / G ** 2
sv = np.linalg.svd(blocks[labels.index("A")].conj().T @ Mq @ E3, compute_uv=False)
O["odd_connector_singular_values"] = sv.tolist(); print("(1d) singular values of the +3 -> A block:", np.round(sv, 10))
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13038.json"), "w"), indent=1, default=str)
