"""Pass 13006, part 2.  All pairs of Hermitian quark mass matrices whose entries are zero, real or purely imaginary (phases quantised in steps of 90 deg), with two or more predictions.  arg det = 0 or pi automatically.
 Eight numbers at v': four mass ratios and |Vus|,|Vcb|,|Vub|,delta (covariance of the free CKM fit).  Equivalent pairs (relabelling, rephasing by i, conjugation) are counted once.  Usage: enumerate | fit <seed of random targets, 0 = data> <min predictions>"""
import itertools, time
from multiprocessing import Pool
from toe_pass13005_common import *
OFF = [(0, 1), (0, 2), (1, 2)]; MDN = 1 / np.array([H.MR[0] * H.MR[1], H.MR[1], 1.]), 1 / np.array([H.MR[2] * H.MR[3], H.MR[3], 1.])
def canon(p):   # p = (diagU, offU, diagD, offD), off 0/1/2 = zero/real/imaginary
    best = None
    for s in itertools.permutations(range(3)):
        for k in ((0, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1)):
            q = []
            for dg, of in ((p[0], p[1]), (p[2], p[3])):
                o = {}
                for (i, j), v in zip(OFF, of): o[i, j] = o[j, i] = 0 if v == 0 else 1 + (v - 1 + k[i] + k[j]) % 2
                q += [tuple(dg[i] for i in s), tuple(o[s[i], s[j]] for i, j in OFF)]
            q = tuple(q)
            if best is None or q > best: best = q
    return best
def enum(lo=5, hi=8):
    D = list(itertools.product((0, 1), repeat=3)); O = list(itertools.product((0, 1, 2), repeat=3)); M = [(d, o) for d in D for o in O if perm(d, o)]
    S = {canon((*a, *b)) for a in M for b in M if lo <= sum(map(bool, sum((*a, *b), ()))) <= hi}; return sorted(S, reverse=True)
def perm(d, o): return (d[0] and d[1] and d[2]) or (d[0] and o[2]) or (d[1] and o[1]) or (d[2] and o[0]) or (o[0] and o[1] and o[2])   # determinant can be nonzero
def target(seed):
    import toe_pass13000_audit as Au
    sys.path.insert(0, os.path.join(ROOT, "research", "coherent_pencil_20261218")); from inverse import mixing
    from scipy.optimize import least_squares
    b = least_squares(lambda p: Au.ck(mixing(*p[:3], delta=p[3])), [.2252, .0446, .004, 1.15], x_scale=[.001, .001, .0001, .05]); C = np.linalg.pinv(b.jac.T @ b.jac); J = np.diag([*(1 / b.x[:3]), 1.]); v = np.r_[np.log(b.x[:3]), b.x[3]]
    if seed: r = np.random.default_rng(seed); v = np.r_[r.uniform(math.log(.05), math.log(.5)), r.uniform(math.log(.01), math.log(.1)), 0, r.uniform(0, 2 * math.pi)]; v[2] = v[0] + v[1] + r.uniform(math.log(.1), 0)
    return v, np.linalg.inv(np.linalg.cholesky(J @ C @ J))
NS = 1500; LM = np.log([H.MR[0], H.MR[1], H.MR[2], H.MR[3]]); SM = np.array([.05, .02, .018, .018])
def mats(tex, x, sg):
    M = []; k = 0
    for dg, of in ((tex[0], tex[1]), (tex[2], tex[3])):
        m = np.zeros((len(x), 3, 3), complex)
        for i in range(3):
            if dg[i]: m[:, i, i] = sg[:, k] * np.exp(x[:, k]); k += 1
        for (i, j), v in zip(OFF, of):
            if v: z = sg[:, k] * np.exp(x[:, k]) * (1 if v == 1 else 1j); m[:, i, j] = z; m[:, j, i] = z.conj(); k += 1
        M.append(m)
    return M
def res(tex, x, sg, T):
    v, W = T; R = []; E = []
    for m in mats(tex, x, sg):
        w, U = np.linalg.eigh(m); o = np.argsort(abs(w), axis=1); w = np.take_along_axis(abs(w), o, 1) + 1e-30; E.append(np.take_along_axis(U, o[:, None, :], 2)); R += [np.log(w[:, 1] / w[:, 0]), np.log(w[:, 2] / w[:, 1])]; tr = np.log(w[:, 2]); R.append(tr)
    V = np.einsum("nji,njk->nik", E[0].conj(), E[1]); a = abs(V) + 1e-30; c13 = np.sqrt(np.maximum(1 - a[:, 0, 2]**2, 1e-30)); J = -V[:, 0, 0] * V[:, 0, 2].conj() * V[:, 1, 2] * V[:, 1, 0].conj()   # arg(-Vud Vub* Vcb Vcd*) = gamma
    d = np.angle(J * np.exp(-1j * v[3])); q = np.stack([np.log(a[:, 0, 1] / c13) - v[0], np.log(a[:, 1, 2] / c13) - v[1], np.log(a[:, 0, 2]) - v[2], d], 1) @ W.T
    m = (np.stack([R[0], R[1], R[3], R[4]], 1) - LM) / SM; return np.concatenate([m, q, np.stack([R[2], R[5]], 1) * 100], 1), a, V
def basis(tex):
    B = [[], []]; k = 0
    for s, (dg, of) in enumerate(((tex[0], tex[1]), (tex[2], tex[3]))):
        for i in range(3):
            if dg[i]: E = np.zeros((3, 3), complex); E[i, i] = 1; B[s].append((k, E)); k += 1
        for (i, j), v in zip(OFF, of):
            if v: E = np.zeros((3, 3), complex); z = 1 if v == 1 else 1j; E[i, j] = z; E[j, i] = np.conj(z); B[s].append((k, E)); k += 1
    return B, k
def resjac(B, n, x, sg, T):   # exact derivatives by first-order perturbation theory
    v, W = T; N = len(x); e = sg * np.exp(x); lw = []; dlw = []; U = []; X = []
    for b in B:
        m = np.zeros((N, 3, 3), complex); dM = np.zeros((N, n, 3, 3), complex)
        for k, E in b: dM[:, k] = e[:, k, None, None] * E
        m = dM.sum(1); w, u = np.linalg.eigh(m); o = np.argsort(abs(w), axis=1); w = np.take_along_axis(w, o, 1); u = np.take_along_axis(u, o[:, None, :], 2); w = np.where(abs(w) < 1e-30, 1e-30, w)
        H = np.einsum("aji,akjl,alm->akim", u.conj(), dM, u, optimize=True); D = w[:, None, :] - w[:, :, None]; D = np.where(abs(D) < 1e-14, np.inf, D); X.append(H / D[:, None]); U.append(u); lw.append(np.log(abs(w))); dlw.append(np.einsum("akii->aki", H).real / w[:, None, :])
    V = np.einsum("nji,njk->nik", U[0].conj(), U[1]); dV = V[:, None] @ X[1] - X[0] @ V[:, None]; V = np.where(abs(V) < 1e-30, 1e-30, V); L = dV / V[:, None]; a = abs(V); c2 = np.maximum(1 - a[:, 0, 2]**2, 1e-12); dc = -a[:, 0, 2, None]**2 * L[:, :, 0, 2].real / c2[:, None]
    J = -V[:, 0, 0] * V[:, 0, 2].conj() * V[:, 1, 2] * V[:, 1, 0].conj(); d = np.angle(J * np.exp(-1j * v[3])); lc = .5 * np.log(c2)
    q = np.stack([np.log(a[:, 0, 1]) - lc - v[0], np.log(a[:, 1, 2]) - lc - v[1], np.log(a[:, 0, 2]) - v[2], d], 1) @ W.T
    dq = np.stack([L[:, :, 0, 1].real - dc, L[:, :, 1, 2].real - dc, L[:, :, 0, 2].real, (L[:, :, 0, 0] - L[:, :, 0, 2] + L[:, :, 1, 2] - L[:, :, 1, 0]).imag], 1); dq = np.einsum("ij,njk->nik", W, dq)
    r = [(lw[s][:, i + 1] - lw[s][:, i] - LM[2 * s + i]) / SM[2 * s + i] for s in (0, 1) for i in (0, 1)]; dr = [(dlw[s][:, :, i + 1] - dlw[s][:, :, i]) / SM[2 * s + i] for s in (0, 1) for i in (0, 1)]
    return np.concatenate([np.stack(r, 1), q, np.stack([lw[0][:, 2], lw[1][:, 2]], 1) * 100], 1), np.concatenate([np.stack(dr, 1), dq, np.stack([dlw[0][:, :, 2], dlw[1][:, :, 2]], 1) * 100], 1)
def fit(a):
    tex, seed, ns, T = a; B, n = basis(tex); rng = np.random.default_rng(7 + seed); x = np.zeros((ns, n)); pm = np.array([rng.permutation(3) for _ in range(ns)]); k = 0
    for s, (dg, of) in enumerate(((tex[0], tex[1]), (tex[2], tex[3]))):
        l = np.log(MDN[s])[pm]
        for i in range(3):
            if dg[i]: x[:, k] = l[:, i] + np.where(rng.random(ns) < .5, 0, rng.uniform(-1, 4, ns) * (l[:, i] < -.1)) + rng.normal(0, .2, ns); k += 1
        for (i, j), v in zip(OFF, of):
            if v: x[:, k] = (l[:, i] + l[:, j]) / 2 + rng.uniform(-1.5, 2.5, ns); k += 1
    sg = rng.choice([-1., 1.], (ns, n)); lam = np.ones(ns) * .1; r, J = resjac(B, n, x, sg, T); c = (r**2).sum(1)
    for it in range(90):
        A = np.einsum("nij,nik->njk", J, J); g = np.einsum("nij,ni->nj", J, r); dA = np.einsum("njj->nj", A) + 1e-6; s = np.linalg.solve(A + (lam[:, None] * dA)[:, :, None] * np.eye(n) + 1e-10 * np.eye(n), -g[..., None])[..., 0]; s = np.clip(np.nan_to_num(s), -1, 1)
        r2, J2 = resjac(B, n, x + s, sg, T); c2 = (r2**2).sum(1); ok = c2 < c; x[ok] += s[ok]; r[ok] = r2[ok]; J[ok] = J2[ok]; c[ok] = c2[ok]; lam = np.where(ok, lam / 4, lam * 4).clip(1e-9, 1e9)
        if it in (15, 40): o = np.argsort(c)[: max(24, len(c) // 5)]; x, sg, lam, r, c, J = x[o], sg[o], lam[o], r[o], c[o], J[o]
    i = int(np.argmin(c)); q, a, V = res(tex, x[i:i+1], sg[i:i+1], T); return tex, 10 - n, float((q**2).sum()), x[i].tolist(), sg[i].tolist(), q[0].tolist(), a[0].tolist()
if __name__ == "__main__":
    if sys.argv[1] == "enumerate": S = enum(); print(len(S), {n: sum(10 - sum(map(bool, sum(t, ()))) == n for t in S) for n in range(2, 6)}); sys.exit()
    seed, mn = int(sys.argv[2]), int(sys.argv[3]); S = [t for t in enum(5, 10 - mn)]; T = target(seed); t0 = time.time()
    with Pool(7) as p: R = p.map(fit, [(t, seed, NS, T) for t in S], chunksize=4)
    from scipy.stats import chi2
    R.sort(key=lambda r: -chi2.logsf(r[2], r[1])); json.dump(dict(seed=seed, target=T[0].tolist(), n=len(S), fits=R[:100] if seed == 0 else [r[:3] for r in R[:60]]), open(os.path.join(ROOT, "data", f"toe_pass13006_texture_{seed}_{mn}.json"), "w"))
    print(f"seed {seed}: {len(S)} textures, {time.time()-t0:.0f} s; with p > 5%:", {n: sum(r[1] == n and chi2.sf(r[2], n) > .05 for r in R) for n in range(mn, 6)}, flush=True)
    if seed == 0: [print(r[1], round(r[2], 2), "p %.3f" % chi2.sf(r[2], r[1]), r[0], np.round(r[5][:8], 1)) for r in R[:25]]
