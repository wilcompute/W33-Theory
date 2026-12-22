"""Pass 13100: the cascade of toe_pass13100_vacuum with random positive starting masses (lambda, Q, Q^c each uniform in 0..2 per field).  Needed: ln(M_Pl/S) = 2.8, 9.1, 15.3."""
import json, os
import numpy as np
from multiprocessing import Pool
import toe_pass13100_vacuum as V
Z = np.load(V.D("toe_pass13100_couplings.npz")); kq, kl, k3 = Z["kq"], Z["kl"], Z["k3"]; f = 2 * .61**2 / (8 * np.pi**2)
def run(seed, x=0., dl=.02, lmax=24.):
    r = np.random.default_rng(seed); d = (lambda n: np.diag(r.uniform(0, 2, n)).astype(complex)) if seed else (lambda n: np.eye(n, dtype=complex)); mL, mQ, mC = d(9), d(7), d(7); aQ = aC = np.eye(7); P = I9 = np.eye(9); out = []; l = 0.
    al, a3, aq, ac = (abs(t)**2 for t in (kl, k3, kq, kq)); tq, tc = np.transpose(kq, (1, 2, 0)), np.transpose(kq, (0, 2, 1)); I7 = np.eye(7); S = lambda Y, A, B: np.tensordot(Y.conj(), np.einsum("ac,bd,cdw->abw", A, B, Y, optimize=True), ([0, 1], [0, 1])); GQ0, GC0 = 3 * S(tq, I7, I9) + 2 * S(k3, I7, I7), 3 * S(tc, I7, I9) + 2 * S(k3, I7, I7); c = 8 / 3 * 4 * .61**2 * x * x / (8 * np.pi**2)
    kD = kq; GL = 3 * S(kD, I7, I7) + 2 * S(kl, I9, I9)
    while l < lmax and len(out) < 5:
        sL = 3 * (S(kD, mQ.T, I7) + S(kD, I7, mC.T)) + 4 * S(kl, mL.T, I9) + (GL @ mL + mL @ GL) / 2; sQ = 3 * (S(tq, mC.T, I9) + S(tq, I7, mL.T)) + 4 * S(k3, mQ.T, I7) + (GQ0 @ mQ + mQ @ GQ0) / 2; sC = 3 * (S(tc, mQ.T, I9) + S(tc, I7, mL.T)) + 4 * S(k3, mC.T, I7) + (GC0 @ mC + mC @ GC0) / 2
        mL = mL - dl * (f * sL - c * I9); mQ = mQ - dl * (f * sQ - c * I7); mC = mC - dl * (f * sC - c * I7); l += dl; w, U = np.linalg.eigh(P @ mL @ P + 1e6 * (I9 - P))
        if w[0] < 0:
            v = U[:, 0]; u, s, vh = np.linalg.svd(np.einsum("abz,z->ab", kD, v)); h = s > .1 * max(s.max(), 1e-9); out.append((round(l, 2), int(h.sum()))); aQ = aQ @ (I7 - u[:, h].conj() @ u[:, h].T); aC = (I7 - vh[h].conj().T @ vh[h]) @ aC; P = P - np.outer(v, v.conj()); kD = np.einsum("ab,bcz,cd->adz", aQ, kq, aC); GL = 3 * S(kD, I7, I7) + 2 * S(kl, I9, I9)
    return out
def minrank(n=300):
    """smallest number of D that a single vacuum direction makes heavy: monomial directions and numerical minimisation of the 5th singular value"""
    from scipy.optimize import minimize
    rk = [int((np.linalg.svd(kq[:, :, z], compute_uv=False) > .1).sum()) for z in range(9)]; r = np.random.default_rng(0)
    def g(x): v = x[:9] + 1j * x[9:]; v = v / np.linalg.norm(v); s = np.linalg.svd(kq @ v, compute_uv=False); return s[4] / s[0]
    return rk, float(min(minimize(g, r.normal(size=18), method="Powell", options=dict(maxiter=6)).fun for _ in range(12)))
def partner_logs(o):
    """-ln of the three lightest D scales, if all seven become heavy"""
    s = [l for l, h in o for _ in range(h)]; return s[-3:] if len(s) == 7 else None
if __name__ == "__main__":
    mr = minrank(); print("D made heavy by one direction:", mr, flush=True); n = 800
    with Pool(4) as P: O = P.map(run, range(1, n + 1), chunksize=20)
    F = np.array([[o[0][0], o[1][0], o[2][0]] for o in O if len(o) >= 3]); d = np.diff(F, axis=1); L = [partner_logs(o) for o in O]; L = np.array([x for x in L if x]); s = np.diff(L, axis=1); pat = {}
    for o in O: k = str([h for _, h in o if h]); pat[k] = pat.get(k, 0) + 1
    r = dict(universal=run(0), n=n, three=len(F), first_median=float(np.median(F[:, 0])), step_medians=np.median(d, 0).tolist(), needed=[2.8, 6.2, 6.2], vev_match_20pct=float((abs(d / 6.2 - 1) < .2).all(1).mean()), vev_total_above_12=float((d.sum(1) > 12.3).mean()), all7=len(L), partner_two_steps=float((s > .01).all(1).sum() / n), partner_total_above_12=float((s.sum(1) > 12.3).sum() / n), partner_match_20pct=float((abs(s / 6.2 - 1) < .2).all(1).sum() / n), patterns=dict(sorted(pat.items(), key=lambda q: -q[1])[:8]), minrank=mr)
    print(r); json.dump(r, open(V.D("toe_pass13100_scan.json"), "w"), indent=1)
