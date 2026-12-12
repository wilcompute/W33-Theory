"""Pass 12903 (Claude track): GUT vector thresholds of the other track's "3+2" pure-650 E6 vacuum (cross-track request of Pass 12902).
 Vacuum, as constructed in analysis/toe_20261201_pure650_hessian_remote.py (other track, 2026-12-01; generators copied verbatim from it):
   x = e_10, y = e_11 (two 27 VEVs), A = diag(W . (2,2,2,-3,-3,0,0,0) / 2) (78 VEV, the "3+2" direction), 650 mediator integrated out.
   Their certificate: stationary (4.7e-15), gauge rank 66, i.e. E6 -> a 12-dimensional group.
 What is computed here (no superpotential exists for this vacuum, so the heavy CHIRAL thresholds cannot be computed):
   (a) the unbroken algebra is su(3) + su(2) + u(1) with the Standard-Model hypercharge on the 27 (checked: Y spectrum of a 27 family + 10 + 1);
   (b) the 66 heavy vector masses as a function of the free VEV ratio rho = |x|^2 / |A|^2 (= |y|^2 / |A|^2) and of |x|/|y|
       (kinetic normalisations are not fixed by the other track's toy potential, so the ratios are scanned);
   (c) the vector part of the delta threshold (SUSY: -2 s per massive vector multiplet, eaten chiral included), with the GUT scale
       fitted on the vectors alone (alpha1 = alpha2); this is the part every completion of this vacuum shares.
 SM indices s1 = 3/5 <Y^2>, s2 = <C2>/3, s3 = <C3>/8 in the GUT normalisation Tr_27 t^2 = 3 (index check: 78 -> 12 each).
usage: py -3 analysis/toe_pass12903_e6_3plus2.py   (~20 s)"""
import json, math, os, time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent; T0 = time.time(); res = {}
C = json.loads((ROOT / "data/toe_20261130_signed_e6_cubic.json").read_text())
W = np.array(C["weights"]); R = np.array(C["simple_roots"]); inv = np.linalg.inv(R.T); cart = R @ R.T / 4
idx = {tuple(w): i for i, w in enumerate(W)}
roots = sorted({tuple(a - b) for a in W for b in W if (a - b) @ (a - b) == 8})


def eps(a, b):
    x = np.rint(inv @ a).astype(int); y = np.rint(inv @ b).astype(int)
    return (-1) ** int(x @ np.tril(cart, -1) @ y + x @ y)


G = []
for r in roots:
    if next(v for v in r if v) != abs(next(v for v in r if v)): continue
    A_ = np.zeros((27, 27))
    for j, w in enumerate(W):
        i = idx.get(tuple(w + r))
        if i is not None: A_[i, j] = eps(r, w)
    G.extend([(A_ + A_.T) / np.sqrt(2), 1j * (A_ - A_.T) / np.sqrt(2)])
G.extend([np.diag(W[:, j] / 2) for j in range(5)] + [np.diag(W[:, 5:].sum(1) / (2 * np.sqrt(3)))])
G = np.array(G, complex); assert len(G) == 78
assert np.max(abs(np.einsum("aij,bij->ab", G.conj(), G) - 6 * np.eye(78))) < 1e-10
T = G / np.sqrt(2)                                                   # GUT normalisation: Tr_27 T_a T_b = 3 delta_ab
# closure: structure constants in this basis (real, since T_a hermitian): [T_a, T_b] = i f_abc T_c
comm = lambda X, Y: X @ Y - Y @ X
f = np.einsum("abij,cji->abc", np.array([[comm(T[a], T[b]) for b in range(78)] for a in range(78)]), T) / (3j)
assert np.max(abs(f.imag)) < 1e-9; f = f.real
recon = np.einsum("abc,cij->abij", f, T) * 1j
assert np.max(abs(recon - np.array([[comm(T[a], T[b]) for b in range(78)] for a in range(78)]))) < 1e-9
ad = lambda c: -1j * np.einsum("a,abc->cb", c, f)                    # adjoint matrix (hermitian) of sum c_a T_a acting on coefficient vectors
print("e6: 78 hermitian generators, Tr_27 = 3, closed (structure constants real)")

x = np.eye(27)[10].astype(complex); y = np.eye(27)[11].astype(complex)
A = np.diag(W @ np.array([2, 2, 2, -3, -3, 0, 0, 0]) / 2).astype(complex)


def vec_blocks():
    Vx = np.array([T[a] @ x for a in range(78)]); Vy = np.array([T[a] @ y for a in range(78)])
    VA = np.array([comm(T[a], A) for a in range(78)]).reshape(78, -1)
    gx = np.real(Vx.conj() @ Vx.T); gy = np.real(Vy.conj() @ Vy.T); gA = np.real(VA.conj() @ VA.T)
    return gx, gy, gA / np.trace(A @ A).real


gx, gy, gA = vec_blocks()                                             # gA per unit Tr A^2
gram0 = gx + gy + gA
ev, U = np.linalg.eigh(gram0); unb = ev < 1e-9 * ev.max()
print(f"unbroken generators: {unb.sum()} (other track: rank 66 -> 12)"); assert unb.sum() == 12
Ub = U[:, unb]
# centre of the unbroken algebra: elements commuting with all unbroken generators
adU = [ad(Ub[:, k]) for k in range(12)]
M = np.vstack([(adm @ Ub) for adm in adU])                            # [u_k, sum c_j u_j] coordinates
_, sv, vh = np.linalg.svd(M); cen = vh[np.sum(sv > 1e-9):].conj()
assert cen.shape[0] == 1
cY = np.real(Ub @ cen[0]); cY /= np.linalg.norm(cY)
tY = np.einsum("a,aij->ij", cY, T)
yev = np.sort(np.real(np.linalg.eigvalsh(tY))) / math.sqrt(3 / 5)
target = np.sort(np.array([1 / 6] * 6 + [-2 / 3] * 3 + [1] + [1 / 3] * 3 + [-1 / 2] * 2 + [-1 / 3] * 3 + [1 / 3] * 3 + [1 / 2] * 2 + [-1 / 2] * 2 + [0, 0]))
okY = np.allclose(yev, target, atol=1e-8) or np.allclose(yev, -target[::-1], atol=1e-8)
print(f"u(1) of the unbroken algebra on the 27, Y = t/sqrt(3/5): {np.round(yev, 4).tolist()}\n  -> SM hypercharge content of 27 = 16+10+1: {okY}")
assert okY
# semisimple part: Casimir of the derived algebra on itself splits su(3) (eigenvalue 3) from su(2) (2)
Pss = Ub @ Ub.T - np.outer(cY, cY)
_, sv, vh = np.linalg.svd(Pss); ss = vh[:11]
Cd = sum(ad(ss[k]) @ ad(ss[k]) for k in range(11))
Cd_ss = np.real(ss.conj() @ Cd @ ss.T)
lev, lvec = np.linalg.eigh(Cd_ss)
print(f"Casimir of the semisimple part on itself: {np.round(lev, 6).tolist()}")
su3 = lvec[:, np.abs(lev - 3) < 1e-6].T @ ss; su2 = lvec[:, np.abs(lev - 2) < 1e-6].T @ ss
assert su3.shape[0] == 8 and su2.shape[0] == 3
Y2 = np.real(ad(cY) @ ad(cY)) * 3 / 5 / (3 / 5)                        # t_Y already GUT normalised: C_1 = t_Y^2
C2 = np.real(sum(ad(v) @ ad(v) for v in su2)); C3 = np.real(sum(ad(v) @ ad(v) for v in su3))


def sidx(V):
    return np.stack([np.einsum("ik,ij,jk->k", V, Y2, V), np.einsum("ik,ij,jk->k", V, C2, V) / 3,
                     np.einsum("ik,ij,jk->k", V, C3, V) / 8], 1)


s78 = sidx(np.eye(78)).sum(0)
print(f"index check: 78 -> {np.round(s78, 6)} (expected 12, 12, 12)"); assert np.allclose(s78, 12)
# hypercharge weights (3/5 Y^2 per state) of the broken generators
GG = math.sqrt(4 * math.pi / 23.16); M12 = 4.1e16; DELTA0 = 0.26


def vector_threshold(rho, xy=1.0):
    """gram = 2 g^2 (rho (|T x|^2 xy + |T y|^2 / xy) + |[T, A]|^2 / Tr A^2); returns delta shift (vector part, scale from vectors)"""
    gram = 2 * GG ** 2 * (rho * (xy * gx + gy / xy) + gA)
    mu2, V = np.linalg.eigh(gram); hv = mu2 > 1e-9 * mu2.max()
    assert hv.sum() == 66
    s = -2 * sidx(V[:, hv]); L = 0.5 * np.log(mu2[hv])
    lns = -((s[:, 0] - s[:, 1]) @ L) / (s[:, 0] - s[:, 1]).sum()
    Dl = (s * (L + lns)[:, None]).sum(0) / (2 * math.pi)
    chk = float(np.ptp(sidx(V).sum(0)))
    sY = sidx(V[:, hv])[:, 0]; spread = float(np.log10(math.sqrt(mu2[hv].max() / mu2[hv].min())))
    return dict(rho=rho, xy=xy, shift=float(Dl[2] - Dl[0]), delta_vectors_only=DELTA0 + float(Dl[2] - Dl[0]), mass_spread_decades=spread,
                universality=chk, n_heavy=int(hv.sum()), split_DL=float(Dl[1] - Dl[0]))


rows = []
for rho in (1e-4, 1e-3, 1e-2, 0.03, 0.1, 0.3, 1, 3, 10, 100, 1e4):
    for xy in (0.1, 1, 10):
        o = vector_threshold(rho, xy); rows.append(o)
        assert o["universality"] < 1e-8
for o in rows:
    if o["xy"] == 1: print(f"rho = |x|^2/|A|^2 = {o['rho']:g}: vector-only delta shift {o['shift']:+.3f} (delta {o['delta_vectors_only']:+.3f}), "
                          f"vector masses span {o['mass_spread_decades']:.2f} decades")
sh = np.array([o["shift"] for o in rows])
print(f"all (rho, |x|/|y|): vector-only shift {sh.min():+.3f} to {sh.max():+.3f}; |0.26 + shift| < 0.5 in {np.mean(np.abs(0.26 + sh) < 0.5):.0%} of the grid")
# crossing: the VEV ratio at which the vector part alone cancels the reference mismatch (delta = 0)
from scipy.optimize import brentq
cross = {}
for xy in (0.1, 1, 10):
    fz = lambda lr: vector_threshold(10 ** lr, xy)["delta_vectors_only"]
    lr = brentq(fz, -1, 1.5, xtol=1e-10); cross[str(xy)] = 10 ** lr
    print(f"|x|/|y| = {xy}: vectors alone give delta = 0 at rho = {10 ** lr:.4f}")
res["rho_cross"] = cross
# limits: A-dominated (rho -> 0): E6 -> SU(5)-like stage? count massless vectors when only A
evA = np.linalg.eigvalsh(gA); evx = np.linalg.eigvalsh(gx + gy)
res.update(unbroken=dict(dim=12, hypercharge_ok=bool(okY), casimir_levels=[float(v) for v in lev]),
           stage_counts=dict(broken_by_A_alone=int(np.sum(evA > 1e-9 * evA.max())), broken_by_x_y_alone=int(np.sum(evx > 1e-9 * evx.max()))),
           rows=rows, shift_range=[float(sh.min()), float(sh.max())],
           meta=dict(source_vacuum="analysis/toe_20261201_pure650_hessian_remote.py (other track)", delta0=DELTA0, M12=M12,
                     note="vector multiplets only (SUSY -2 s each); heavy chiral thresholds need a superpotential, which the vacuum lacks"))
print(f"breaking stages: A alone breaks {res['stage_counts']['broken_by_A_alone']} generators, x and y alone {res['stage_counts']['broken_by_x_y_alone']}")
json.dump(res, open(ROOT / "data/toe_pass12903_e6_3plus2.json", "w"), indent=1, default=float)
print(f"wrote data/toe_pass12903_e6_3plus2.json ({time.time() - T0:.0f} s)")
