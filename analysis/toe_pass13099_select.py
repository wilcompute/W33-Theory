"""Pass 13099.  (a) does an E8-symmetric exchange rule select a flux?  (b) can down-type partners also come from the bulk?  (c) how large a hierarchy do the couplings at
the symmetric Tian-Yau point give by themselves, with computed normalisations?"""
import json, os, sys, itertools
from collections import Counter
from fractions import Fraction
import numpy as np
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
def roots120():
    import toe_pass13098_e8 as E
    r = E.roots(); L = r[[tuple(x) > tuple(-x) for x in r]]; g = abs(L @ L.T) // 4; A = (g == 1).astype(int); w = Counter(np.rint(np.linalg.eigvalsh(A)).astype(int).tolist()); full = r @ r.T // 4; return dict(n=len(L), degree=sorted(set(A.sum(0).tolist())), spectrum=dict(sorted(w.items())), signed={int(k): int(v) for k, v in Counter(full[0].tolist()).items()})
def bulk_down():
    """E7 -> SO(10) x U(1)_{B-L flux a} x U(1)' flux b: the real 10 appears with b and -b.  Number of (3,1,1)_{-2/3} = h1(b+a) + h1(b-a); a^2 = -2"""
    out = set()
    for b2 in range(-30, 0, 2):
        for ab in range(-8, 9):
            if ab * ab > 2 * -b2: continue
            h = [-1 - (b2 - 2 + s * 2 * ab) // 2 for s in (1, -1)]
            if min(h) >= 0: out.add(sum(h))
    return sorted(out)[:6]
def couplings():
    import toe_pass13095_swap as T
    b = json.load(open(os.path.join(R, "data", "toe_pass13099_basis.json"))); Q = [tuple(m) for m in b["1"]]; L = [tuple(m) for m in b["0"]]; W = T.poly({tuple(x): int(max(x) == 3) for x in T.comps(3, 4)})
    for i in range(4): e = [0] * 11; e[i] = e[4 + i] = e[10] = 1; W[tuple(e)] = 1                                   # bilinear with unit coefficients, as in toe_pass13099_norms
    B, I = T.ideal(W, 3, 0); phi, nf = T.functional(T.dense(B, I)); ix = {m: i for i, m in enumerate(B)}; assert nf == 1; K = np.array([[[int(phi[ix[T.add(T.add(q, T.swap(c)), l)]]) for l in L] for c in Q] for q in Q]); P = T.P
    v = K[K != 0]; u = pow(int(v[0]), P - 2, P); K = K * u % P
    def rat(x):
        for d in range(1, 23):
            for s in (1, -1):
                n = s * x * d % P
                if n <= 22: return float(Fraction(s * n, d))
        raise ValueError(x)
    return np.vectorize(lambda x: rat(int(x)) if x else 0.)(K)
if __name__ == "__main__":
    out = dict(roots=roots120(), bulk_down=bulk_down()); print(out, flush=True); K = couplings(); print("nonzero Q Q^c lambda couplings", int((K != 0).sum()), "values", dict(Counter(np.round(abs(K[K != 0]), 4).tolist())))
    G = {tuple(r["m"]): r["G"] for r in json.load(open(os.path.join(R, "data", "toe_pass13099_norms.json")))["rows"]}; b = json.load(open(os.path.join(R, "data", "toe_pass13099_basis.json"))); g = np.array([G[tuple(m)] for m in b["1"]]); n = 1 / np.sqrt(np.outer(g, g)); r = np.random.default_rng(0); Z = []
    for _ in range(4000): v = r.normal(size=9) + 1j * r.normal(size=9); s = np.linalg.svd((K @ v) * n, compute_uv=False); Z.append(np.log(s[0] / s[-1]))
    out["couplings"] = dict(nonzero=int((K != 0).sum()), rank=int(np.linalg.matrix_rank((K @ v) * n)), median_log_spread=float(np.median(Z)), q999=float(np.quantile(Z, .999)), needed=12.33); print(out["couplings"]); json.dump(out, open(os.path.join(R, "data", "toe_pass13099_select.json"), "w"), indent=1)
