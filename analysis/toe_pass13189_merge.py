"""Pass 13189 C: does the E8 cost stop height carriers from merging if they may use two or three directions?  energy per pair (units g^2): V = |sum_i [P_i, P_i^+]|^2 / 2 + 2 sum_{i<j} |[P_i, P_j]|^2 for P_i in (27,3).
 written with E6 and family exchange: D^2 term from generators of E6, family SU(3); commutator: |eps_abc d_ijk P_i^{j a} P_j^{k b}|^2.  merging content J = same-place pairs that form a third carrier.
 (1) all amounts free; (2) equal amounts in each direction enforced; (3) with an extra cubic cost c |J|^2: smallest c for which the lowest state has no merging.  forces left in E6 and with 12 as target."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize
import toe_pass13180_law as L
G = 1j * L.compact(L.algebra()); q = np.einsum("aij,bji->ab", G, G).real; w, v = np.linalg.eigh(q); G = np.einsum("ab,aij->bij", v * np.sqrt(3 / w), G); E3 = L.E; d = L.d
LA = np.array([np.diag([1, -1, 0]), np.diag([1, 1, -2]) / 3 ** .5] + [m for a in range(3) for b in range(a) for m in ((lambda x: (x + x.T, 1j * (x - x.T)))(np.outer(np.eye(3)[a], np.eye(3)[b])))]) / 2
def parts(x, n):
    p = (x[: 81 * n] + 1j * x[81 * n:]).reshape(n, 27, 3); D = np.einsum("nia,Aij,nja->A", p.conj(), G, p, optimize=True).real; T = np.einsum("nia,Aab,nib->A", p.conj(), LA, p, optimize=True).real; F = 0.
    Q = np.einsum("ijk,nja,mkb->nmiab", d, p, p, optimize=True); C = np.einsum("nmiab,abc->nmic", Q, E3); F = .5 * (abs(C) ** 2).sum() / 2; J = .5 * (abs(Q) ** 2).sum(); return p, (D @ D + T @ T) / 2, F, J
def total(x, n, c, fix):
    x = x.reshape(2, n, -1); x = (x / np.sqrt((x ** 2).sum((0, 2), keepdims=True) * n) if fix else x / np.linalg.norm(x)).reshape(-1); _, D, F, J = parts(x, n); return D + 2 * F * .5 * 2 + c * J
def job(z):
    n, c, fix = z; best = None
    for s in range(6):
        r = np.random.default_rng(s); o = minimize(total, r.normal(size=162 * n), args=(n, c, fix), method="L-BFGS-B", jac=grad, options=dict(maxiter=400)); best = o if best is None or o.fun < best.fun else best
    x = best.x.reshape(2, n, -1); x = (x / np.sqrt((x ** 2).sum((0, 2), keepdims=True) * n) if fix else x / np.linalg.norm(x)).reshape(-1); p, D, F, J = parts(x, n); M = np.einsum("Aij,nja->Anai", G, p).reshape(78, -1); R = np.c_[M.real, M.imag]; return dict(directions=n, extra=c, equal=fix, energy=float(best.fun), D=float(D), commutator=float(F), merging=float(J), forces=int(78 - np.linalg.matrix_rank(R, 2e-2)))
def grad(x, n, c, fix):
    y = x.reshape(2, n, -1); nr = np.sqrt((y ** 2).sum((0, 2), keepdims=True) * n) if fix else np.linalg.norm(y); y = y / nr; u = y.reshape(-1); p = (u[:81 * n] + 1j * u[81 * n:]).reshape(n, 27, 3); D = np.einsum("nia,Aij,nja->A", p.conj(), G, p, optimize=True).real; T = np.einsum("nia,Aab,nib->A", p.conj(), LA, p, optimize=True).real
    g = np.einsum("A,Aij,nja->nia", D, G, p, optimize=True) + np.einsum("A,Aab,nib->nia", T, LA, p, optimize=True); Q = np.einsum("ijk,nja,mkb->nmiab", d, p, p, optimize=True); C = np.einsum("nmiab,abc->nmic", Q, E3)
    g = g + np.einsum("nmic,abc,ijk,mkb->nja", C, E3, d, p.conj(), optimize=True) + c * np.einsum("nmiab,ijk,mkb->nja", Q, d, p.conj(), optimize=True)
    h = 2 * np.r_[g.real.reshape(-1), g.imag.reshape(-1)].reshape(2, n, -1); h = h - y * ((h * y).sum((0, 2), keepdims=True) * n if fix else (h * y).sum()); return (h / nr).reshape(-1)
if __name__ == "__main__":
    x = np.random.default_rng(3).normal(size=324); e = np.random.default_rng(4).normal(size=324); print("slope", (total(x + 1e-5 * e, 2, .3, True) - total(x - 1e-5 * e, 2, .3, True)) / 2e-5, grad(x, 2, .3, True) @ e); print(len(G), "check family Casimir", np.trace(np.einsum("Aij,Ajk->ik", LA, LA)).real / 3)
    J = [(n, c, f) for n, f in ((1, True), (2, False), (2, True), (3, True)) for c in (0., .1, .3, .5)]
    with ProcessPoolExecutor(6) as ex: o = list(ex.map(job, J))
    for z in o: print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in z.items()})
    json.dump(o, open("../data/toe_pass13189_merge.json", "w"), indent=1)
