"""Pass 13100: radiative fixing of the vacuum values with the physical couplings of the symmetric Tian-Yau point.
Step 1: normalised couplings k_abc = e^K |kappa_abc| / sqrt(Ga Gb Gc), kappa_abc = int Omega^2 (A_a A_b A_c), by Monte Carlo.  Control: quintic at psi = 0,
exact (Gamma(3/5)^3 Gamma(1/5) / (Gamma(2/5)^3 Gamma(4/5)))^(5/2) = 1.5556.  Selection rules and ratios (1 : 1/3) from the ring are used to average.
Step 2: Y = sqrt(2) g k; one-loop flow of the soft masses of all lambda (9), Q (7), Q^c (7), SU(3)^3 symmetric, no mirrors, no gauge loops; when a lambda direction turns
negative it condenses, the D, D^c it couples to become heavy and leave the loops of the other lambda."""
import itertools, json, math, os, sys
import numpy as np
from collections import Counter
import toe_pass13099_norms as N
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); D = lambda f: os.path.join(R, "data", f)
def det3(A, B, C):
    """third derivative of det(aA + bB + cC)"""
    o = 0
    for p in itertools.permutations((A, B, C)): o = o + np.linalg.det(np.stack([p[0][:, :, 0], p[1][:, :, 1], p[2][:, :, 2]], 2))
    return o
def quintic(seed, n=3000):
    rng = np.random.default_rng(seed); Z = N.roots_on_line(*N.line(rng, n, 5), 5).reshape(-1, 5); f, g = N.mono([1] * 5); X = N.CI([5], lambda Z: (Z**5).sum(1)[:, None], lambda Z: 5 * Z[:, None]**4)
    om, G, res = X.geom(Z, [(lambda Z: -5 * f(Z)[:, None], lambda Z: -5 * g(Z)[:, None])]); w = om / np.linalg.det(G[0]).real; g_ = N.stats(w, res)[0][0]; A = X.A[0]; return abs(np.sum(w * X.h2 * det3(A, A, A)) / w.sum()) / g_**1.5
def ring():
    """exact cubic couplings (up to one common factor) for lambda^3, Q Q^c lambda, Q^3"""
    import toe_pass13095_swap as T
    from fractions import Fraction
    b = json.load(open(D("toe_pass13099_basis.json"))); Q, L = ([tuple(m) for m in b[k]] for k in "10"); W = T.poly({tuple(x): int(max(x) == 3) for x in T.comps(3, 4)})
    for i in range(4): e = [0] * 11; e[i] = e[4 + i] = e[10] = 1; W[tuple(e)] = 1
    B, I = T.ideal(W, 3, 0); phi, nf = T.functional(T.dense(B, I)); assert nf == 1; ix = {m: i for i, m in enumerate(B)}; P = T.P; k = lambda a, b, c: int(phi[ix[T.add(T.add(a, b), c)]])
    ten = [np.array([[[k(a, b, c) for c in C] for b in BB] for a in A]) for A, BB, C in ((Q, [T.swap(q) for q in Q], L), (L, L, L), (Q, Q, Q))]; v = ten[0][ten[0] != 0][0]; u = pow(int(v), P - 2, P)
    def rat(x):
        x = int(x) * u % P
        for d in range(1, 23):
            for s in (1, -1):
                if s * x * d % P <= 22: return s * (s * x * d % P * s) / d * s if False else float(Fraction(s * (s * x * d % P), d))
        raise ValueError(x)
    return [np.vectorize(rat)(t) for t in ten]
def mc(q):
    n, seed, mons, trip = q; Z = N.ty_points(np.random.default_rng(seed), n); X = N.CI([4, 4], N.tP, N.tdP); om, (a, b), res = X.geom(Z, [N.deform(m) for m in mons]); d = lambda s: np.linalg.det(a + s * b).real; w = om / ((d(1) - d(-1)) / 2 - np.linalg.det(b).real); w /= w.sum(); m = len(mons)
    G = np.array([[np.sum(w * (np.einsum("nij,nji->n", X.A[i], X.A[j].conj()) - res[i][1] * res[j][1].conj())) + np.sum(w * res[i][1]) * np.sum(w * res[j][1]).conj() for j in range(m)] for i in range(m)]); return G, [np.sum(w * X.h2 * det3(X.A[i], X.A[j], X.A[k])) for i, j, k in trip]
def physical(seeds=12, n=300):
    from multiprocessing import Pool
    import toe_pass13095_swap as T
    b = json.load(open(D("toe_pass13099_basis.json"))); Q, L = b["1"], b["0"]; KQ, KL, K3 = ring(); mons = Q + L; tr = [t for t in itertools.combinations_with_replacement(range(7, 16), 3) if KL[t[0] - 7, t[1] - 7, t[2] - 7]][:14] + [t for t in itertools.combinations_with_replacement(range(7), 3) if K3[t]][:8]
    with Pool(3) as P: O = P.map(mc, [(n, 100 + s, mons, tr) for s in range(seeds)], chunksize=1)
    G = np.mean([o[0] for o in O], 0); GQ = np.diag(G)[:7].real; c = np.array([o[1] for o in O]); m = c.mean(0); e = c.std(0) / seeds**.5; ref = np.array([KL[t[0] - 7, t[1] - 7, t[2] - 7] if t[0] > 6 else K3[t] for t in tr]); r = abs(m) / abs(ref)
    odd = [float(abs(G[i, j]) / math.sqrt(abs(G[i, i] * G[j, j]))) for i in range(7) for j in range(i)]; return dict(GQ=GQ.tolist(), GL=[[[z.real, z.imag] for z in x] for x in G[7:, 7:]], scale=float(np.median(r)), spread=[float(r.min()), float(r.max())], err=float(np.median(abs(e) / abs(ref))), offdiag_Q=max(odd)), (KQ, KL, K3)
def norm(p, K):
    GL = np.array(p["GL"]) @ [1, 1j]; GQ = np.array([.0162 if round(g, 3) > .0125 else .0091 for g in p["GQ"]]); q = 1 / np.sqrt(GQ); GL = np.where(abs(GL) > .12 * np.sqrt(np.outer(np.diag(GL).real, np.diag(GL).real)), GL, 0); w, V = np.linalg.eigh((GL + GL.conj().T) / 2); H = (V / np.sqrt(w)) @ V.conj().T; s = p["scale"]
    return s * np.einsum("abc,a,b,cz->abz", K[0], q, q, H), s * np.einsum("abc,ax,by,cz->xyz", K[1], H, H, H, optimize=True), s * np.einsum("abc,a,b,c->abc", K[2], q, q, q)
def cascade(kq, kl, k3, g=.61, x=0., steps=6, lmax=60., dl=.002):
    f = 2 * g * g / (8 * math.pi**2); mL, mQ, mC = np.eye(9, dtype=complex), np.eye(7, dtype=complex), np.eye(7, dtype=complex); aQ, aC = np.eye(7), np.eye(7); P = np.eye(9); out = []; l = 0.; gq = 4 * g * g * x * x / (8 * math.pi**2)
    E = lambda Y, A, B, C: np.einsum("abz,ac,bd,cdw->zw", Y.conj(), A, B, Y, optimize=True)
    while l < lmax and len(out) < steps:
        kD = np.einsum("ab,bcz,cd->adz", aQ, kq, aC); I7, I9 = np.eye(7), np.eye(9); GL = 3 * E(kD, I7, I7, 0) + 2 * E(kl, I9, I9, 0)
        sL = 3 * (E(kD, mQ.T, I7, 0) + E(kD, I7, mC.T, 0)) + 2 * (E(kl, mL.T, I9, 0) + E(kl, I9, mL.T, 0)) + (GL @ mL + mL @ GL) / 2
        tq, tc = np.transpose(kq, (1, 2, 0)), np.transpose(kq, (0, 2, 1)); GQ = 3 * E(tq, I7, I9, 0) + 2 * E(k3, I7, I7, 0); GC = 3 * E(tc, I7, I9, 0) + 2 * E(k3, I7, I7, 0)
        sQ = 3 * (E(tq, mC.T, I9, 0) + E(tq, I7, mL.T, 0)) + 2 * (E(k3, mQ.T, I7, 0) + E(k3, I7, mQ.T, 0)) + (GQ @ mQ + mQ @ GQ) / 2; sC = 3 * (E(tc, mQ.T, I9, 0) + E(tc, I7, mL.T, 0)) + 2 * (E(k3, mC.T, I7, 0) + E(k3, I7, mC.T, 0)) + (GC @ mC + mC @ GC) / 2
        c = 8 / 3 * gq; mL = mL - dl * f * sL + dl * c * I9; mQ = mQ - dl * f * sQ + dl * c * I7; mC = mC - dl * f * sC + dl * c * I7; l += dl
        w, V = np.linalg.eigh(P @ mL @ P + 1e6 * (I9 - P))
        if w[0] < 0:
            v = V[:, 0]; M = np.einsum("abz,z->ab", kD, v); u, s, vh = np.linalg.svd(M); h = s > .1 * max(s.max(), 1e-9); out.append(dict(ln=l, heavy=int(h.sum()), deg=int((w < 1e-3).sum()), weights=np.round(abs(v)**2, 2).tolist())); aQ = aQ @ (I7 - (u[:, h].conj() @ u[:, h].T)); aC = (I7 - (vh[h].conj().T @ vh[h])) @ aC if h.any() else aC; P = P - np.outer(v, v.conj())
    return out
if __name__ == "__main__":
    ex = (math.gamma(.6)**3 * math.gamma(.2) / math.gamma(.4)**3 / math.gamma(.8))**2.5; c = [quintic(s) for s in range(6)]; print("quintic coupling: exact %.4f MC %.4f +- %.4f" % (ex, np.mean(c), np.std(c) / 6**.5), flush=True)
    p, K = physical(); json.dump(p, open(D('toe_pass13100_norm.json'), 'w'), indent=1); print("scale", p["scale"], "range over couplings", p["spread"], "stat", p["err"], "max off-diagonal Q", p["offdiag_Q"], flush=True); kq, kl, k3 = norm(p, K); print("largest |k|: QQcL %.2f LLL %.2f QQQ %.2f" % tuple(abs(t).max() for t in (kq, kl, k3)))
    out = dict(quintic=dict(exact=ex, mc=float(np.mean(c)), err=float(np.std(c) / 6**.5)), norm=p, kmax=[float(abs(t).max()) for t in (kq, kl, k3)], runs=[])
    np.savez(D("toe_pass13100_couplings.npz"), kq=kq, kl=kl, k3=k3)
    for g, x in ((.61, 0.), (.61, .5)): r = cascade(kq, kl, k3, g, x, 3, 24., .01); out["runs"].append(dict(g=g, x=x, cascade=r)); print("g", g, "gaugino", x, [(round(o["ln"], 2), o["heavy"], o["deg"]) for o in r], flush=True)
    json.dump(out, open(D("toe_pass13100_vacuum.json"), "w"), indent=1)
