r"""Pass 12799 (4): the truncation law on other lattices, harmonic level.
Pure ring exchange on spin-S links: each link sits in z_p plaquettes, so the unitarity defect induces U_ind = 2 z_p J eta / S^2, while the
magnetic stiffness is K = 2 J eta (Debye-Waller eta cancels).  Static coupling: V(r) = U G(r) -> U A_G / r, photon omega = sqrt(U K) c_geom |k|,
so  alpha = U A_G / c = (A_G / c_geom) sqrt(U/K) = (A_G / c_geom) sqrt(z_p) / S   (lengths in bond units).
A_G: long-range coefficient of the site Green function of the Gauss (graph) Laplacian; c_geom^2 = lim lambda_T(k)/k^2 for the plaquette
curl operator C (lambda_T: transverse eigenvalues of C^dag C).  Both computed by Bloch Fourier transform.
Lattices: simple cubic (square plaquettes; check: alpha = 1/(2 pi S)) and diamond with hexagonal rings (= pyrochlore quantum spin ice).
usage: py -3 analysis/explore_pass12799_lattices.py"""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)

def bloch(links, rings, nsub, kvec):
    """links: list of (sub_from, sub_to, cell_offset_of_to); rings: list of list of (link_index, cell, sign). Returns C(k) (rings x links) and D(k) (sites x links)."""
    C = np.zeros((len(rings), len(links)), complex)
    for i, ring in enumerate(rings):
        for (j, R, s) in ring: C[i, j] += s * np.exp(1j * kvec @ R)
    D = np.zeros((nsub, len(links)), complex)
    for j, (a, b, R) in enumerate(links): D[a, j] += -1; D[b, j] += np.exp(1j * kvec @ R)   # divergence (out minus in), sign convention irrelevant
    return C, D

def analyse(name, links, rings, nsub, basis_pos, bond, vsite, z_p):
    out = {}
    for eps in (0.02, 0.01):
        lamT, lamL = [], []
        for kd in (np.array([1, 0, 0]), np.array([1, 1, 0]) / np.sqrt(2), np.array([1, 1, 1]) / np.sqrt(3)):
            k = eps * kd
            C, D = bloch(links, rings, nsub, k)
            ev = np.sort(np.linalg.eigvalsh(C.conj().T @ C).real); nz = ev[ev > 1e-12]
            lamT.append(nz[:2] / eps ** 2)
            evL = np.sort(np.linalg.eigvalsh(D @ D.conj().T).real); lamL.append(evL[0] / eps ** 2)
        out[eps] = (np.array(lamT), np.array(lamL))
    lamT, lamL = out[0.01]
    cgeom = float(np.sqrt(lamT.mean())); kappa = float(np.mean(lamL))   # L(k) ~ kappa k^2 per sublattice-averaged acoustic mode
    # acoustic mode of D D^dag gives kappa per unit cell over nsub sites -> per-site Green coefficient A_G = vsite/(kappa*?)
    # For nsub sites/cell the acoustic eigenvector is uniform (amplitude 1/sqrt(nsub)); G(r) ~ (Vcell/nsub) / (kappa_site * 4 pi r) with kappa_site = kappa/... see note
    Vcell = vsite * nsub
    A_G = Vcell / (nsub * kappa / nsub * nsub) / (4 * np.pi) if False else (Vcell / nsub) / (kappa / nsub * nsub) / (4 * np.pi)
    res = dict(name=name, z_p=z_p, c_geom=cgeom, isotropy_T=float(lamT.std() / lamT.mean()), kappa=kappa, A_G=float(A_G), A_G_times_4pi=float(4 * np.pi * A_G),
               alpha_times_S=float(A_G / cgeom * np.sqrt(z_p)))
    return res

# ---- simple cubic: one site, links x,y,z; plaquettes xy, yz, zx
e = np.eye(3)
links_c = [(0, 0, e[m]) for m in range(3)]
rings_c = []
for (m, n) in ((0, 1), (1, 2), (2, 0)):
    rings_c.append([(m, np.zeros(3), 1), (n, e[m], 1), (m, e[n], -1), (n, np.zeros(3), -1)])
cub = analyse("simple cubic", links_c, rings_c, 1, None, 1.0, 1.0, 4)

# ---- diamond: FCC primitive cells, A at 0, B at (1,1,1)/4 a; bond length 1 -> a = 4/sqrt(3)
a = 4 / np.sqrt(3); A1 = np.array([0, 1, 1]) * a / 2; A2 = np.array([1, 0, 1]) * a / 2; A3 = np.array([1, 1, 0]) * a / 2; Amat = np.vstack([A1, A2, A3])
dvec = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) * a / 4
bpos = dvec[0]
# B site of cell R is at R + bpos; A(R) bonds to B(R + R_j) with R_j + bpos - 0 = dvec[j]  -> R_j = dvec[j] - bpos
Rj = [dvec[j] - bpos for j in range(4)]
links_d = [(0, 1, Rj[j]) for j in range(4)]          # link j: A(0) -> B(R_j)
def lattice_coords(R):
    return np.round(np.linalg.solve(Amat.T, R)).astype(int)
# enumerate the chair 6-rings through A(0) geometrically (12 per atom), then express each as oriented links (j, A-cell)
import itertools as _it
from scipy.spatial import cKDTree
pts = {}
for i1, i2, i3 in _it.product(range(-3, 4), repeat=3):
    R = i1 * A1 + i2 * A2 + i3 * A3; pts[(0, i1, i2, i3)] = R; pts[(1, i1, i2, i3)] = R + bpos
keys = list(pts); P = np.array([pts[k] for k in keys]); T = cKDTree(P)
nb = {n: [m for m in T.query_ball_point(P[n], 1.01) if m != n] for n in range(len(keys))}
o = keys.index((0, 0, 0, 0)); cycles = {}
def dfs(path):
    if len(path) == 6:
        if o in nb[path[-1]]: cycles.setdefault(frozenset(path), path + [o])
        return
    for m in nb[path[-1]]:
        if m not in path: dfs(path + [m])
dfs([o])
def link_of(u, v):                       # oriented A->B link containing sites u, v; returns (j, Acell tuple), sign (+1 if traversed A->B)
    ku, kv = keys[u], keys[v]
    A_, B_, s = (ku, kv, 1) if ku[0] == 0 else (kv, ku, -1)
    dv = pts[B_] - pts[A_]; j = int(np.argmin(np.linalg.norm(dvec - dv, axis=1)))
    return (j, A_[1:]), s
rings_raw = []
for cyc in cycles.values():
    rings_raw.append([link_of(cyc[t], cyc[t + 1]) for t in range(6)])
def canon(ring):                          # translation- and orientation-independent key
    m = np.array(min(l[0][1] for l in ring))
    k1 = frozenset((l[0][0], tuple(np.array(l[0][1]) - m), l[1]) for l in ring)
    k2 = frozenset((l[0][0], tuple(np.array(l[0][1]) - m), -l[1]) for l in ring)
    return min(sorted(k1), sorted(k2))
orbits = {}
for r in rings_raw: orbits.setdefault(tuple(canon(r)), r)
rings_d = [[(l[0][0], np.array(l[0][1]) @ Amat, l[1]) for l in r] for r in orbits.values()]
vsite_d = abs(np.linalg.det(Amat)) / 2
dia = analyse("diamond (hexagon rings; pyrochlore QSI)", links_d, rings_d, 2, None, 1.0, vsite_d, 6)
dia["rings_per_cell"] = len(rings_d); dia["rings_through_A0"] = len(rings_raw)
pace = 0.08
for r in (cub, dia):
    r["alpha_S_half_large_S_law"] = 2 * r["alpha_times_S"]
    r["alpha_S_half_with_cubic_small_S_factor_0p90"] = 0.90 * 2 * r["alpha_times_S"]
out = dict(cubic=cub, diamond=dia, pace_qsi_alpha=pace)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12799_lattices.json"), "w"), indent=1, default=float)
for r in (cub, dia): print(json.dumps({k: (round(v, 5) if isinstance(v, float) else v) for k, v in r.items()}))
print("check cubic alpha*S = 1/(2pi) =", round(1 / (2 * np.pi), 5))
