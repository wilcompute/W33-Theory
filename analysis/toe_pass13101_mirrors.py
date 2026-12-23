"""Pass 13101: the vacuum cascade when the four mirror quarks are already heavy: random 3-dimensional subspaces of the seven Q and Q^c (Q^c = swap of Q, or independent),
all nine lambda kept.  Question: do the three remaining down-type partners get three separate scales?  Also the dimension count for low-rank directions."""
import json, os
import numpy as np
from collections import Counter
from multiprocessing import Pool
import toe_pass13100_vacuum as V
Z = np.load(V.D("toe_pass13100_couplings.npz")); K, KL = Z["kq"], Z["kl"]; f = 2 * .61**2 / (8 * np.pi**2); I3, I9 = np.eye(3), np.eye(9)
S = lambda Y, A, B: np.tensordot(Y.conj(), np.einsum("ac,bd,cdw->abw", A, B, Y, optimize=True), ([0, 1], [0, 1]))
def plane(r): return np.linalg.qr(r.normal(size=(7, 3)) + 1j * r.normal(size=(7, 3)))[0]
def run(q, dl=.04, lmax=24.):
    seed, parity, uni = q; r = np.random.default_rng(seed); A = plane(r); B = A if parity else plane(r); Y0 = np.einsum("abz,ai,bj->ijz", K, A, B); d = lambda n: np.eye(n, dtype=complex) if uni else np.diag(r.uniform(0, 2, n)).astype(complex); mL, mQ, mC = d(9), d(3), d(3); Y = Y0; P = I9; tq, tc = np.transpose(Y0, (1, 2, 0)), np.transpose(Y0, (0, 2, 1)); l = 0.; v = []; GQ, GC = 3 * S(tq, I3, I9), 3 * S(tc, I3, I9); M = np.zeros((3, 3), complex); aQ = aC = I3
    while l < lmax and len(v) < 6:
        G = 3 * S(Y, I3, I3) + 2 * S(KL, I9, I9); sL = 3 * (S(Y, mQ.T, I3) + S(Y, I3, mC.T)) + 4 * S(KL, mL.T, I9) + (G @ mL + mL @ G) / 2; sQ = 3 * (S(tq, mC.T, I9) + S(tq, I3, mL.T)) + (GQ @ mQ + mQ @ GQ) / 2; sC = 3 * (S(tc, mQ.T, I9) + S(tc, I3, mL.T)) + (GC @ mC + mC @ GC) / 2
        mL, mQ, mC = mL - dl * f * sL, mQ - dl * f * sQ, mC - dl * f * sC; l += dl; w, U = np.linalg.eigh(P @ mL @ P + 1e6 * (I9 - P))
        if w[0] < 0:
            u = U[:, 0]; v.append(l); M = M + np.exp(-l) * np.einsum("ijz,z->ij", Y0, u); a, s, b = np.linalg.svd(np.einsum("ijz,z->ij", Y, u)); h = s > .1; aQ = aQ @ (I3 - a[:, h].conj() @ a[:, h].T); aC = (I3 - b[h].conj().T @ b[h]) @ aC; Y = np.einsum("ab,bcz,cd->adz", aQ, Y0, aC); P = P - np.outer(u, u.conj())
    s = np.linalg.svd(M, compute_uv=False) + 1e-300; return v[:3], (float(np.log(s[0] / s[1])), float(np.log(s[1] / s[2])))
def lowrank():
    """generic linear systems: smallest rank r with (n - r)^2 <= dim (or (n-r)(n-r+1)/2 for symmetric matrices)"""
    g = lambda n, dim, sym: next(r for r in range(n + 1) if ((n - r) * (n - r + 1) // 2 if sym else (n - r)**2) <= dim); return {"7x7, 9 fields": g(7, 8, 0), "7x7 symmetric, 6 even fields": g(7, 5, 1), "3x3, 9 fields": g(3, 8, 0), "3x3 symmetric, 6 even fields": g(3, 5, 1), "3x3, 3 fields": g(3, 2, 0)}
if __name__ == "__main__":
    out = dict(lowrank=lowrank()); print(out["lowrank"], flush=True)
    with Pool(8) as P:
        for name, par, uni, n in (("equal masses, parity", 1, 1, 80), ("random masses, parity", 1, 0, 240), ("random masses, no parity", 0, 0, 240)):
            O = P.map(run, [(s, par, uni) for s in range(1, n + 1)], chunksize=5); s = np.array([o[1] for o in O]); s = np.minimum(s, 60); r = dict(n=n, median_steps=np.median(s, 0).tolist(), total_above_12=float((s.sum(1) > 12.3).mean()), both_above_3=float((s > 3).all(1).mean()), match_20pct=float((abs(s / 6.2 - 1) < .2).all(1).mean())); out[name] = r; print(name, r, flush=True)
    json.dump(out, open(V.D("toe_pass13101_mirrors.json"), "w"), indent=1)
