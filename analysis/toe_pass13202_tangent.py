"""Pass 13202 A: every small change of a class at once.  lam = the Higgs functional (R lam = 0, R = relations x monomials of degree six).
 a change of the coefficients keeps the Higgs at first order if  u . dR lam = 0  for every left null vector u of R;  then  dlam = - R^+ dR lam.
 the masses that appear are  p . T(dlam) . q  for massless p, q (any polynomial lifts).  up and neutrino use the same lam.
 question: is there a direction with a charm mass and a neutrino matrix of rank at most one?"""
import json, sys
import numpy as np
import scipy.linalg as sl
import toe_pass13199_proton as L
import toe_pass13200_class as C
import toe_pass13200_slope as Z
import toe_pass13201_shape as S
def setup(seed, zeros, mod={}):
    c, q = Z.coefs(seed)
    for t in zeros: c[t] = 0
    for t, v in mod.items(): c[t] *= v
    return c, q
def tangent(c, q, sg=1):
    """list of allowed directions and, for the two tables of the Higgs with charge sg*h, the derivative of the massless block"""
    ix, R = Z.rel(c, q, sg * Z.HH + 2 * Z.SH); U, s, V = np.linalg.svd(R); r = int((s > 1e-9 * s[0]).sum()); lam = V[r:].conj()
    assert len(lam) == 1; lam = lam[0]; null = U[:, r:].conj().T; pin = np.linalg.pinv(R, rcond=1e-9); par = list(Z.TT) + [("q", m) for m in q]; D = []
    for t in par:
        c1, q1 = {k: 0. for k in c}, {k: 0. for k in q}; (q1 if t[0] == "q" else c1)[t[1] if t[0] == "q" else t] = 1.; D.append(Z.rel(c1, q1, sg * Z.HH + 2 * Z.SH)[1] @ lam)
    D = np.array(D).T; ok = sl.null_space(null @ D, rcond=1e-9); dl = -pin @ D @ ok; K = Z.quotient(c); o = {}
    T = lambda nm, v: (lambda x, y: np.array([[v[ix[Z.add(a, b)]] for b in Z.BAS[y]] for a in Z.BAS[x]]))(*Z.CH[nm][:2])
    for nm in Z.CH:
        x, y, s_ = Z.CH[nm]
        if s_ != sg: continue
        M = K[x].T @ T(nm, lam) @ K[y]; u, sv, vh = np.linalg.svd(M); k = int((sv > 1e-8).sum()); p, w = K[x] @ u[:, k:].conj(), K[y] @ vh[k:].conj().T; o[nm] = np.array([p.T @ T(nm, dl[:, i]) @ w for i in range(ok.shape[1])])
    return ok, par, o
def ranks(v, tol=1e-8): s = np.linalg.svd(v.reshape(len(v), -1), compute_uv=False) if v.size else np.zeros(1); return int((s > tol * max(1, s[0])).sum())
def report(c, q):
    ok, par, o = tangent(c, q); u, n = o["up"], o["neutrino"]; f = lambda v: v.reshape(len(v), -1); j = np.c_[f(u), f(n)]; kn = sl.null_space(f(n).T, rcond=1e-8); free = ranks(np.tensordot(kn.T, u, 1)) if kn.size and u.size else 0
    img = np.linalg.svd(j)[2][:ranks(j)].conj() if ranks(j) else np.zeros((0, j.shape[1])); nu = f(u).shape[1]; best = None
    return dict(directions=int(ok.shape[1]), parameters=len(par), up_block=list(u.shape[1:]), nu_block=list(n.shape[1:]), up_rank=ranks(u), nu_rank=ranks(n), joint=ranks(j), charm_without_neutrino=free)
if __name__ == "__main__":
    o = {}
    for nm, z in (("N", C.FIVE), ("N special", C.FIVE + [C.SMALL]), ("charm class", S.Z3)): o[nm] = [report(*setup(s, z)) for s in (5, 6, 7)]; print(nm, o[nm][0], "same for all:", all(x == o[nm][0] for x in o[nm]))
    json.dump(o, open("../data/toe_pass13202_tangent.json", "w"), indent=1)
