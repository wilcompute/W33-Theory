"""Pass 13114, idea 3: fusion rules versus groups versus random zeros for quark mass matrices.

One Higgs class per sector, one label per field, entry allowed iff Q x R x H contains 1. A pair of zero patterns
with n entries has 2n-9+c real parameters (c = connected components of the Q-u-d graph) after rephasing.
A physical phase with nothing decoupled needs n >= 9; n = 9 has exactly as many parameters as data (10).
All n = 9 pairs are fitted; then we ask which of them fusion rules and abelian groups realise.
"""
import json, itertools, numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
PERM = list(itertools.permutations(range(3)))

def rings():
    R = {}
    for N in range(3, 10):          # Z2 gauging of Z_N: classes [k]
        c = range(N // 2 + 1); R[f"Z~{N}"] = (len(c), lambda a, b, h, N=N: any((a + s * b + r * h) % N == 0 for s in (1, -1) for r in (1, -1)))
    for k in range(2, 7):           # su(2)_k, labels 2j
        R[f"su2_{k}"] = (k + 1, lambda a, b, h, k=k: (a + b + h) % 2 == 0 and abs(a - b) <= h <= min(a + b, 2 * k - a - b))
    R["Fib"] = (2, lambda a, b, h: sorted((a, b, h)) != [0, 0, 1])
    def rep(chars, sizes):          # characters table rows=irreps
        ch = np.array(chars, complex); s = np.array(sizes); n = s.sum()
        return len(ch), lambda a, b, h: round((s * ch[a] * ch[b] * ch[h]).sum().real / n) > 0
    w = np.exp(2j * np.pi / 3); p = (1 + 5**.5) / 2; q = 1 - p
    R["Rep(S3)"] = rep([[1, 1, 1], [1, 1, -1], [2, -1, 0]], [1, 2, 3])
    R["Rep(A4)"] = rep([[1, 1, 1, 1], [1, 1, w, w * w], [1, 1, w * w, w], [3, -1, 0, 0]], [1, 3, 4, 4])
    R["Rep(S4)"] = rep([[1, 1, 1, 1, 1], [1, -1, 1, 1, -1], [2, 0, 2, -1, 0], [3, 1, -1, 0, -1], [3, -1, -1, 0, 1]], [1, 6, 3, 8, 6])
    R["Rep(A5)"] = rep([[1, 1, 1, 1, 1], [3, -1, 0, p, q], [3, -1, 0, q, p], [4, 0, 1, -1, -1], [5, 1, -1, 0, 0]], [1, 15, 20, 12, 12])
    G = {f"Z{N}": (N, lambda a, b, h, N=N: (a + b + h) % N == 0) for N in range(2, 10)}
    return R, G

def canon(u, d):
    """u,d 3x3 bool -> canonical form under common row and separate column permutations"""
    best = None
    for r in PERM:
        k = tuple(tuple(sorted(tuple(int(m[i, j]) for i in r) for j in range(3))) for m in (u, d))
        if best is None or k < best: best = k
    return best
def mats(k): return [np.array(c).T.astype(bool) for c in k]
def rank3(m): return any(all(m[i, p[i]] for i in range(3)) for p in PERM)
def ncomp(u, d):
    p = list(range(9))
    def f(x):
        while p[x] != x: x = p[x]
        return x
    for o, m in ((3, u), (6, d)):
        for i, j in zip(*np.nonzero(m)): p[f(i)] = f(o + j)
    return len({f(x) for x in range(9)})
def realised(nl, ok):
    T = np.array([[[ok(a, b, h) for h in range(nl)] for b in range(nl)] for a in range(nl)]); S = set()
    for q in itertools.combinations_with_replacement(range(nl), 3):
        pats = {}
        for h in range(nl):
            cols = sorted({tuple(T[list(q), b, h]) for b in range(nl)})
            for c in itertools.combinations_with_replacement(cols, 3):
                m = np.array(c).T
                if rank3(m): pats[c] = m
        L = [m for m in pats.values()]; n = [m.sum() for m in L]
        for i, a in enumerate(L):
            for j, b in enumerate(L):
                if n[i] + n[j] == 9: S.add(canon(a, b))
    return S

# running quark masses at M_Z (GeV) and CKM, errors rounded up; 10 data
OBS = np.log([1.27e-3, .62, 168., 2.7e-3, .054, 2.85, .2250, .0418, .0037, 3.1e-5])
ERR = np.array([.2, .04, .015, .1, .06, .02, .005, .02, .04, .05])
def fit(key, starts=60):
    u, d = mats(key); iu, idn = np.nonzero(u), np.nonzero(d); nu = len(iu[0]); seed = int(''.join(str(b) for m in key for c in m for b in c), 2) % 2**32; r = np.random.default_rng(seed)
    # the single physical phase sits on an edge that closes the unique cycle
    edges = [("u", i, j) for i, j in zip(*iu)] + [("d", i, j) for i, j in zip(*idn)]
    cyc = next(e for e in range(9) if ncomp(*[np.array([[(s, i, j) in edges[:e] + edges[e + 1:] for j in range(3)] for i in range(3)]) for s in "ud"]) == 1)
    def res(x):
        a = np.exp(np.clip(x[:9], -40, 12)).astype(complex); a[cyc] *= np.exp(1j * x[9]); Mu = np.zeros((3, 3), complex); Md = Mu.copy(); Mu[iu] = a[:nu]; Md[idn] = a[nu:]
        Uu, su, _ = np.linalg.svd(Mu); Ud, sd, _ = np.linalg.svd(Md); V = (Uu.conj().T @ Ud)[::-1, ::-1]
        J = abs((V[0, 1] * V[1, 2] * V[0, 2].conj() * V[1, 1].conj()).imag)
        o = np.array([*su[::-1], *sd[::-1], abs(V[0, 1]), abs(V[1, 2]), abs(V[0, 2]), J]); return (np.log(np.maximum(o, 1e-30)) - OBS) / ERR
    best = (1e99, None)
    for _ in range(starts):
        x0 = np.concatenate([r.uniform(OBS[0] - 1, OBS[2], nu), r.uniform(OBS[3] - 1, OBS[5], 9 - nu), [r.uniform(0, 6.28)]])
        try: s = least_squares(res, x0, method="lm", max_nfev=500)
        except Exception: continue
        if 2 * s.cost < best[0]: best = (2 * s.cost, s.x)
        if best[0] < 1e-3: break
    return key, float(best[0])

def family_count():
    """N_f allowed by c_- = (Weyl per family) N_f / 2 = 0 mod 24 (arXiv:2312.14928), for contents used in this repo"""
    from math import gcd
    return {k: 48 // gcd(48, n) for k, n in {"15 (no nu_R)": 15, "16 (one family)": 16, "27 of E6": 27, "32 (16 + seesaw partners 16)": 32, "24": 24}.items()}

if __name__ == "__main__":
    R, G = rings(); allp = set()
    M = [np.array(b, bool).reshape(3, 3) for b in itertools.product((0, 1), repeat=9)]; M = [m for m in M if rank3(m)]
    for a in M:
        for b in M:
            if a.sum() + b.sum() == 9: allp.add(canon(a, b))
    con = sorted(k for k in allp if ncomp(*mats(k)) == 1); print("pairs", len(allp), "connected", len(con), flush=True)
    with Pool(4) as p: F = dict(p.imap_unordered(fit, con, chunksize=2))
    good = {k for k, v in F.items() if v < 4}
    def rate(S): S = S & set(con); return dict(realised=len(S), viable=len(S & good))
    fus = {n: realised(*v) for n, v in R.items()}; ab = {n: realised(*v) for n, v in G.items()}
    FU, AB = set().union(*fus.values()), set().union(*ab.values())
    from scipy.stats import hypergeom
    a, b = rate(FU), rate(AB); ntot, ngood = len(con), len(good)
    out = dict(connected_pairs=ntot, viable=ngood, marginal_4_to_25=sum(4 <= v < 25 for v in F.values()), fusion=a, abelian=b, fusion_not_abelian=rate(FU - AB), abelian_not_fusion=rate(AB - FU),
               p_value_fusion=float(hypergeom.sf(a["viable"] - 1, ntot, ngood, a["realised"])), p_value_abelian=float(hypergeom.sf(b["viable"] - 1, ntot, ngood, b["realised"])),
               per_ring={n: rate(S) for n, S in {**fus, **ab}.items()}, minimal_family_number=family_count(),
               viable_patterns=[dict(up=mats(k)[0].astype(int).tolist(), down=mats(k)[1].astype(int).tolist(), chi2=F[k], rings=[n for n, S in {**fus, **ab}.items() if k in S]) for k in sorted(good)])
    json.dump(out, open("data/toe_pass13114_fusion.json", "w"), indent=1); print(json.dumps({k: v for k, v in out.items() if k != "viable_patterns"}, indent=1))
