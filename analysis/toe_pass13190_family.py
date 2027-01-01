"""Pass 13190 E: (1) family mass steps from the turn: exchange of circle states with phase p gives factors pi cot(pi p) (spin 1/2) or (pi / sin(pi p))^2 (spinless); labels (x, -x, 0) at x = .4 and 1/2; (2) the cubic of E8 alone: Y_fg = eps_fgc H_c, antisymmetric: masses 0, m, m.
 (3) no merging if each label keeps its amount (family turn forbids exchange of label numbers): minimise the E8 cost with label 1: 7/9, label 2: 2/9 in the 27; does each become a pure label (E6 -> SO(10)) or the merging form (52 forces)?  with extra symmetric cost c |J|^2."""
import itertools, json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize
import toe_pass13189_merge as M
d, G, LA = M.d, M.G, M.LA; w = np.array([7 / 9, 2 / 9])
def cost(x, c):
    y = x.reshape(2, 2, 27); y = y / np.sqrt((y ** 2).sum((0, 2)))[None, :, None] * np.sqrt(w)[None, :, None]; p = y[0] + 1j * y[1]; D = np.einsum("fi,Aij,fj->A", p.conj(), G, p, optimize=True).real; S = p.conj() @ p.T; T = np.array([np.trace(l[:2, :2] @ S.T).real for l in LA]); Q = np.einsum("ijk,fj,gk->fgi", d, p, p); C = Q[0, 1] - Q[1, 0]; return (D @ D + T @ T) / 2 + .5 * 2 * (abs(C) ** 2).sum() * .5 + c * .5 * (abs(Q) ** 2).sum(), p, Q
def job(c):
    b = min((minimize(lambda x: cost(x, c)[0], np.random.default_rng(s).normal(size=108), method="L-BFGS-B", options=dict(maxiter=300, maxfun=10 ** 6)) for s in range(5)), key=lambda o: o.fun); e, p, Q = cost(b.x, c); R = lambda P: int(78 - np.linalg.matrix_rank((lambda m: np.c_[m.real, m.imag])(np.einsum("Aij,fj->Afi", G, P).reshape(78, -1)), 1e-2)); return dict(extra=c, energy=float(e), merging=float(.5 * (abs(Q) ** 2).sum()), forces_first=R(p[:1]), forces_both=R(p))
if __name__ == "__main__":
    o = dict(steps={}, cubic=np.linalg.svd(np.array([[0, 1., .3], [-1, 0, .2], [-.3, -.2, 0]]), compute_uv=False).tolist())
    for x in (.4, .5):
        for e in (.02,): o["steps"]["%g" % x] = dict(spin_half=[float(abs(np.pi / np.tan(np.pi * p)) * e / 1) for p in (x, -x, e / np.pi)], spinless=[float((np.sin(np.pi * .02) / np.sin(np.pi * p)) ** 2) for p in (x, -x, .02)])
    with ProcessPoolExecutor(5) as ex: o["labels_kept"] = list(ex.map(job, (0., .2, .4, .45, .55, .6, .8, 1.)))
    [print(k, v) for k, v in o["steps"].items()]; print(np.round(o["cubic"], 4)); [print(z) for z in o["labels_kept"]]; json.dump(o, open("../data/toe_pass13190_family.json", "w"), indent=1)
