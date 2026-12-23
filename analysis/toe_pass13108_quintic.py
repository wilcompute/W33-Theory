"""Pass 13108: physical normalisation of the family cubic on the free C5 quotient of the Fermat quintic (rank-3 monad of toe_20261211_quintic_c5_mirror_free_cubic_monad.py).
Points on random lines; Kaehler potential (1/4) ln s^+ H s with degree-4 monomials, H fitted to constant det g / |Omega|^2; fibre metric on V = restriction of an ambient 6x6 metric A(z) from
sections of V*(m) (Donaldson T iteration, trace part fixed by det = const); matter forms dbar S, F S = q, with |dbar S|^2 minimised over smooth sections of V.
Units: overlap 1 for the three constant forms of a torus, 2/sqrt3 for the Kaehler modulus of the standard embedding, so coupling = overlap x gauge coupling."""
import itertools as it, json, math, os, sys, time
import numpy as np
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); B, C = [0, 1, 2, 3, 4, 0], [0, 1, 4]
COEF = np.array([[7, 2, 6, 8, 9, 7], [1, 3, 2, 8, 6, 6], [8, 9, 5, 5, 5, 4]], float); VAR = np.array([[(b - c) % 5 for b in B] for c in C])
EXACT = np.array([-126885004451180909987891980031, -56168248071967318808961719412, 64541710436643016023797482176, -2948552904265086718442240247024, -3922505008335562440637293896448, -5763133659966321104688348251136, 39890134756243868507855447919552, 58343501606646480934404542690304, 84459713004023132930040164855808, 120544768459452208193553584314368], float)
REPS = [(0, 0, 1, 1, 0), (0, 1, 0, 0, 1), (2, 0, 0, 0, 0)]
def tensor(v): T = np.zeros((3, 3, 3)); K = list(it.combinations_with_replacement(range(3), 3)); return np.array([[[v[K.index(tuple(sorted((i, j, k))))] for k in range(3)] for j in range(3)] for i in range(3)])
def mons(d): return np.array([a for a in it.product(range(d + 1), repeat=5) if sum(a) == d])
def ev(M, z): return np.prod(z[:, None, :]**M[None], axis=2)
def dev(M, z, W):
    """holomorphic derivatives of monomials along W[:, :, a]"""
    out = 0
    for i in range(5): N = M.copy(); N[:, i] -= 1; ok = N[:, i] >= 0; N[~ok] = 0; out = out + (M[:, i] * ok * ev(N, z))[:, :, None] * W[:, i, None, :]
    return out
def points(n, seed):
    r = np.random.default_rng(seed); a, b = (r.normal(size=(n // 5, 5)) + 1j * r.normal(size=(n // 5, 5)) for _ in "ab"); co = np.array([math.comb(5, k) * (a**(5 - k) * b**k).sum(1) for k in range(6)]); C_ = np.zeros((n // 5, 5, 5), complex); C_[:, 1:, :4] = np.eye(4); C_[:, :, 4] = -(co[:5] / co[5]).T; t = np.linalg.eigvals(C_); z = (a[:, None] + t[..., None] * b[:, None]).reshape(-1, 5); z /= np.linalg.norm(z, axis=1)[:, None]
    for _ in range(3): z = z - (z**5).sum(1)[:, None] * (z**4).conj() / 5 / (abs(z)**8).sum(1)[:, None]; z /= np.linalg.norm(z, axis=1)[:, None]
    return z
def frames(z):
    """tangent frames W (n,5,3) and Omega(W1,W2,W3)"""
    q = np.linalg.qr(np.stack([z.conj(), z**4], 1).conj().transpose(0, 2, 1), mode="complete")[0]; W = q[:, :, 2:]; n = (5 * z**4).conj(); return W, np.linalg.det(np.concatenate([z[:, :, None], W, n[:, :, None]], 2)) / (abs(5 * z**4)**2).sum(1)
def smin(z, coef): return np.linalg.svd(coef[None] * z[:, VAR], compute_uv=False)[:, 2]
def chart(p, W, t):
    """point of X with affine coordinates t around p"""
    n = (p**4).conj() / np.linalg.norm(p**4); z0 = p + t @ W.T; s = np.zeros(len(t), complex)
    for _ in range(12): y = z0 + s[:, None] * n; s = s - (y**5).sum(1) / (5 * (y**4 @ n))
    return z0 + s[:, None] * n, abs((((z0 + s[:, None] * n)**5).sum(1))) < 1e-10
def centres(coef, seed=0, n=100000):
    """local minima of the smallest singular value of the monad map on X"""
    r = np.random.default_rng(seed); z = points(n, seed + 77); s = smin(z, coef); out = []
    for i in np.argsort(s)[:60]:
        p, b, h = z[i], s[i], .15
        if any(abs(np.vdot(q, p)) > .97 for q, _ in out): continue
        for _ in range(45):
            W = frames(p[None])[0][0]; y, ok = chart(p, W, h * (r.normal(size=(60, 3)) + 1j * r.normal(size=(60, 3)))); y = y[ok] / np.linalg.norm(y[ok], axis=1)[:, None]; v = smin(y, coef); j = np.argmin(v)
            if v[j] < b: p, b = y[j], v[j]
            else: h *= .6
        if not any(abs(np.vdot(q, p)) > .995 for q, _ in out): out.append((p, b))
    return out
R0, R1 = .004, .35
def sample(n, seed, cen, frac=.5):
    """points and inverse densities with respect to the Fubini-Study volume: random lines mixed with scale-invariant clouds around the centres"""
    if not cen: z = points(n, seed); return z, np.ones(len(z)) / len(z)
    r = np.random.default_rng(seed + 5); nl = int(n * (1 - frac)) // 5 * 5; k = (n - nl) // len(cen); Z = [points(nl, seed)]; FR = [frames(p[None])[0][0] for p, _ in cen]
    for (p, _), W in zip(cen, FR): u = r.normal(size=(k, 6)); u /= np.linalg.norm(u, axis=1)[:, None]; t = (u[:, :3] + 1j * u[:, 3:]) * np.exp(r.uniform(math.log(R0), math.log(R1), k))[:, None]; y, ok = chart(p, W, t); Z.append(y[ok] / np.linalg.norm(y[ok], axis=1)[:, None])
    z = np.concatenate(Z); Wz = frames(z)[0]; dens = nl / (5 * math.pi**3 / 6) * np.ones(len(z))
    for (p, _), W in zip(cen, FR):
        a = z @ p.conj(); t = (z / a[:, None]) @ W.conj(); rr = np.linalg.norm(t, axis=1); m = np.where((rr > R0) & (rr < R1))[0]; y, ok = chart(p, W, t[m]); same = ok & (np.linalg.norm(y - z[m] / a[m, None], axis=1) < 1e-6); m = m[same]; J = np.einsum("ic,nib->ncb", W.conj(), Wz[m]) / a[m, None, None] - t[m][:, :, None] * np.einsum("i,nib->nb", p.conj(), Wz[m])[:, None] / a[m, None, None]; dens[m] += k * abs(np.linalg.det(J))**2 / (math.pi**3 * rr[m]**6 * math.log(R1 / R0))
    return z, 1 / dens / (5 * math.pi**3 / 6)
H_ = lambda M: M.conj().swapaxes(-1, -2)
ORB = {}
def kaehler(z, W, om, w, k=4):
    M = mons(k); cl = [tuple(sorted(a)) for a in M]; names = sorted(set(cl)); idx = np.array([names.index(c) for c in cl]); s, d = ev(M, z), dev(M, z, W); m = np.array([math.factorial(k) / np.prod([math.factorial(i) for i in a]) for a in M])
    def g(p): h = m * np.exp(np.r_[0, p])[idx]; e = (abs(s)**2 @ h); v = np.einsum("nm,m,nma->na", s.conj(), h, d); return (np.einsum("nma,m,nmb->nab", d.conj(), h, d) / e[:, None, None] - v.conj()[:, :, None] * v[:, None, :] / e[:, None, None]**2) / k
    def eta(p): r = np.linalg.det(g(p)).real / abs(om)**2; return r / (w @ r)
    n = min(len(z), 4000); f = lambda p: np.sqrt(w[:n]) * (np.linalg.det(g(p)[:n]).real / abs(om[:n])**2 / (w[:n] @ (np.linalg.det(g(p)[:n]).real / abs(om[:n])**2) / w[:n].sum()) - 1)
    return g, eta, f, len(names) - 1
def ricci(z, W, om, w):
    n = min(len(z), 4000); g, _, f, np_ = kaehler(z[:n], W[:n], om[:n], w[:n] / w[:n].sum()); p = least_squares(f, np.zeros(np_)).x; g2, eta, _, _ = kaehler(z, W, om, w); e0, e = eta(np.zeros(np_)), eta(p); G = g2(p); G = G / (np.linalg.det(G).real / abs(om)**2)[:, None, None]**(1 / 3); return G, float(w @ abs(e0 - 1)), float(w @ abs(e - 1))
def bundle(z, w, F, m, steps=12):
    """ambient metric: A = P^+ G^-1 P with P = degree m-1 monomials x e_i; T iteration on V*(m). returns Ginv in the monomial basis"""
    M = mons(m - 1); n = len(M); s = ev(M, z) * np.sqrt([math.factorial(m - 1) / np.prod([math.factorial(i) for i in a]) for a in M]); G = np.eye(6 * n, dtype=complex); N = np.linalg.svd(F)[2].conj().swapaxes(-1, -2)[:, :, 3:]
    S = np.einsum("nm,nia->nmia", s, N).reshape(len(z), 6 * n, 3)                     # section (m,i) acts on a frame vector a
    ch = np.array([(a @ np.arange(5) - B[i]) % 5 for a in M for i in range(6)]); mask = ch[:, None] == ch[None]
    Gi = G
    for _ in range(steps if m > 0 else 0):
        h = H_(S) @ (Gi @ S); hi = np.linalg.inv(h); R = np.einsum("n,npa,nab,nqb->pq", w, S, hi, S.conj(), optimize=True); R = R.real * mask; R = (R + R.T) / 2; e, U = np.linalg.eigh(R); keep = e > 1e-6 * e[-1]; Gi = (U[:, keep] / e[keep]) @ U[:, keep].conj().T; Gi = Gi + 0j
    return M, n, Gi
def ambient(z, W, M, n, Gi):
    c = np.sqrt([math.factorial(M[0].sum()) / np.prod([math.factorial(i) for i in a]) for a in M]); s, d = ev(M, z) * c, dev(M, z, W) * c[None, :, None]; T = Gi.reshape(n, 6, n, 6); L = np.einsum("minj,pn->pmij", T, s, optimize=True); A = np.einsum("pm,pmij->pij", s.conj(), L, optimize=True); dbA = np.einsum("pma,pmij->paij", d.conj(), L, optimize=True); ddA = np.einsum("pma,minj,pnb->pabij", d.conj(), T, d, optimize=True); return A, dbA, ddA
def compute(npts=20000, m=2, d=1, seed=1, coef=COEF, steps=12, flat=False, cen=None):
    z, w = sample(npts, seed, centres(coef) if cen is None else cen); W, om = frames(z); w = w / (abs(z)**8).sum(1); w /= w.sum(); g, s0, s1 = ricci(z, W, om, w)
    if flat: g = np.einsum("nia,nib->nab", W.conj(), W); g = g / (np.linalg.det(g).real / abs(om)**2)[:, None, None]**(1 / 3)
    E = H_(np.linalg.inv(np.linalg.cholesky(g))); W = W @ E; om = om * np.linalg.det(E)                  # orthonormal frame
    F = coef[None] * z[:, VAR]; dF = np.stack([coef[None] * W[:, :, a][:, VAR] for a in range(3)], 1); M, n, Gi = bundle(z, w, F, m, steps); A, dbA, ddA = ambient(z, W, M, n, Gi)
    X = np.linalg.solve(A, H_(F)); Y = F @ X; det = (np.linalg.det(A) * np.linalg.det(Y)).real; nf = det**(-1 / 3); Yi = np.linalg.inv(Y); L = X @ Yi; P = np.eye(6) - L @ F
    N = np.linalg.svd(F)[2].conj().swapaxes(-1, -2)[:, :, 3:]; R = np.linalg.inv(np.linalg.cholesky(H_(N) @ A @ N)); N = N @ H_(R)                   # A-orthonormal frame of V
    dbX = np.linalg.solve(A[:, None], H_(dF) - dbA @ X[:, None]); lam = dbX @ Yi[:, None]                                                       # dbar L before projection
    dN = -np.einsum("nij,najk,nkl->nail", L, dF, N); dA = H_(dbA); cur = sum(H_(N) @ ddA[:, a, a] @ N + H_(N) @ dbA[:, a] @ dN[:, a] + H_(dN[:, a]) @ dA[:, a] @ N + H_(dN[:, a]) @ A @ dN[:, a] - (H_(N) @ dbA[:, a] @ N + H_(dN[:, a]) @ A @ N) @ (H_(N) @ dA[:, a] @ N + H_(N) @ A @ dN[:, a]) for a in range(3)); cur = cur - np.trace(cur, axis1=1, axis2=2)[:, None, None] / 3 * np.eye(3); hym = float(w @ np.linalg.norm(cur, axis=(1, 2)))
    q = np.zeros((len(z), 3, 3), complex)
    for i, r in enumerate(REPS): q[:, 0, i] = np.prod(z**np.array(r), axis=1)
    pr = H_(N) @ A                                                                                                                                # components in the orthonormal frame
    a0 = np.einsum("nki,naij,njl->nakl", pr, lam, q, optimize=True)                                                                            # (n, abar, fibre, family)
    M1, M2 = mons(d + 1), mons(d); u1, u2, du2 = ev(M1, z), ev(M2, z).conj(), dev(M2, z, W).conj(); idx = [(i, j, k) for i in range(6) for j, a in enumerate(M1) for k, b in enumerate(M2) if (a @ np.arange(5) - b @ np.arange(5) + B[i]) % 5 == 0]
    I, J, K = np.array(idx).T; FL = np.einsum("nki,naij,njl->nakl", pr, lam, F, optimize=True); base = u1[:, J]
    T = pr[:, :, I, None] * du2[:, K, :][:, None] - np.einsum("nakl->nkla", FL)[:, :, I, :] * u2[:, K][:, None, :, None]; T = (T * base[:, None, :, None]).transpose(0, 3, 1, 2)
    wt = np.sqrt(w * nf)[:, None, None, None]; Tm = (T * wt).reshape(-1, len(idx)); am = (a0 * wt).reshape(-1, 3); GG = (Tm.conj().T @ Tm).real; hh = (Tm.conj().T @ am).real; e, U = np.linalg.eigh(GG); kp = e > 1e-9 * e[-1]; c = U[:, kp] @ ((U[:, kp].T @ hh) / e[kp][:, None]); a = a0 - np.einsum("naki,ij->nakj", T, c, optimize=True); g0 = (am.conj().T @ am).real
    G = np.einsum("n,naki,nakj->ij", w * nf, a.conj(), a, optimize=True)
    V6 = np.concatenate([N, L], 2); vol = np.linalg.det(V6); eps = [(p, np.linalg.det(np.eye(3)[list(p)])) for p in it.permutations(range(3))]
    lamb = lambda f: np.array([[[sum(sp * sq * np.sum(w * vol / om.conj() * f[:, p[0], q_[0], i] * f[:, p[1], q_[1], j] * f[:, p[2], q_[2], k]) for p, sp in eps for q_, sq in eps) for k in range(3)] for j in range(3)] for i in range(3)])
    Lm, L0 = lamb(a), lamb(a0); x, y = tensor(EXACT).ravel(), Lm.ravel(); fit = (x @ y) / (x @ x); return dict(npts=npts, m=m, d=d, seed=seed, sigma=[s0, s1], hym=hym, gram0=g0.tolist(), gram=G.real.tolist(), im=float(abs(G.imag).max() / abs(G).max()), overlap=(fit * x).real.reshape(3, 3, 3).tolist(), mismatch=float(np.linalg.norm(y - fit * x) / np.linalg.norm(y)), mismatch0=float(np.linalg.norm(L0.ravel() - (x @ L0.ravel()) / (x @ x) * x) / np.linalg.norm(L0)), phase=float(np.angle(fit)), unit=float(np.mean(abs(om)**2 * 1.)), scale=abs(fit), frame=float(abs(vol).std()))
def constant(q):
    """Monte Carlo estimate of the ten holomorphic overlaps with the simplest representatives (A = 1); they do not depend on metrics or representatives"""
    n, seed, coef, cen = q; coef = COEF if coef is None else np.array(coef); out = []
    for b in range(n // 20000):
        z, w = sample(20000, seed * 1000 + b, cen); W, om = frames(z); w = w / (abs(z)**8).sum(1); F = coef[None] * z[:, VAR]; Yi = np.linalg.inv(F @ H_(F)); L = H_(F) @ Yi; Q = np.stack([np.prod(z**np.array(r), axis=1) for r in REPS], 1); P = np.eye(6) - L @ F; v = np.stack([P @ (H_(coef[None] * W[:, :, a][:, VAR]) @ Yi[:, :, :1]) for a in range(3)], 1)[..., 0]     # q = (Q_i, 0, 0): all forms are Q_i v
        core = 6 * np.linalg.det(np.concatenate([v.transpose(0, 2, 1), L], 2)) / om.conj(); out.append([np.sum(w * core * Q[:, i] * Q[:, j] * Q[:, k]) / np.sum(w) for i, j, k in it.combinations_with_replacement(range(3), 3)])
    return np.array(out)
def physical(o):
    """canonical fields: directions v_i with W = sum_i (v_i.phi)^3 (times g); returns |v_i|^3 and cosines"""
    G, T = np.array(o["gram"]), np.array(o["overlap"]); T = tensor(EXACT) * o.get("const", o["scale"]); R = np.linalg.inv(np.linalg.cholesky(G)).T; Y = np.einsum("abc,ai,bj,ck->ijk", T, R, R, R); r = np.random.default_rng(0).normal(size=(2, 3)); m = np.linalg.solve(np.einsum("ijk,k->ij", Y, r[0]), np.einsum("ijk,k->ij", Y, r[1])); e, U = np.linalg.eig(m); U = U.real; s = np.einsum("abc,ai,bi,ci->i", Y, U, U, U); v = np.linalg.inv(U) * np.cbrt(s)[:, None]; n = np.linalg.norm(v, axis=1); o_ = np.argsort(-n); v = v[o_]; n = n[o_]; assert np.allclose(np.einsum("ia,ib,ic->abc", v, v, v), Y, atol=1e-8 * abs(Y).max()); return dict(kappa=(n**3).tolist(), cos=((v @ v.T) / np.outer(n, n)).tolist(), v=v.tolist(), Y=Y.tolist())
def one(q):
    kw = q; o = compute(**kw); o["const"] = CONST; f = physical(o); o.update(f); o["flat"] = kw.get("flat", False); o["steps"] = kw.get("steps", 12); return o
CONST = 1.0514e-36   # overlap / exact integer, from constant()
if __name__ == "__main__":
    from multiprocessing import Pool
    t = time.time(); c = centres(COEF)
    with Pool(8) as P: R = np.concatenate(P.map(constant, [(100000, s, None, c) for s in range(8)]))
    m, e = R.mean(0), R.std(0) / math.sqrt(len(R)); wt = (EXACT / e)**2; CONST_ = float(abs((m / EXACT * wt).sum() / wt.sum())); print("constant", CONST_, "ratios", np.round(m / EXACT / CONST_, 3).tolist()); assert abs(CONST_ / CONST - 1) < .01
    Q = [dict(npts=20000, m=1, d=1, seed=1, cen=c, flat=True, steps=0), dict(npts=20000, m=1, d=1, seed=1, cen=c, steps=0), dict(npts=20000, m=1, d=1, seed=1, cen=c), dict(npts=20000, m=2, d=1, seed=1, cen=c), dict(npts=20000, m=2, d=1, seed=2, cen=c), dict(npts=14000, m=3, d=1, seed=1, cen=c)]
    with Pool(3) as P: O = P.map(one, Q, chunksize=1)
    for o in O: print(o["m"], o["d"], "flat" if o["flat"] else "", o["steps"], "sigma %.4f hym %.3f mismatch %.3f" % (o["sigma"][1], o["hym"], o["mismatch"]), "kappa/g", np.round(o["kappa"], 4), "cos", np.round([o["cos"][0][1], o["cos"][0][2], o["cos"][1][2]], 3))
    json.dump(dict(constant=CONST_, ratios=[[a.real, a.imag] for a in (m / EXACT / CONST_)], ratio_err=(e / abs(EXACT) / CONST_).tolist(), smallest_singular_values=[float(b) for _, b in c], runs=O), open(os.path.join(HERE, "..", "data", "toe_pass13108_quintic.json"), "w"), indent=1, default=float); print(round(time.time() - t), "s")
