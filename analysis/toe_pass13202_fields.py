"""Pass 13202 C: fields for every good sextic F of part B.  c_i . F = 0 is linear in the coefficients of the field, and (x_W quintic) . F = 0 is linear in the quintic; take a random member (mod p) and test:
 three families in every charge, exactly one Higgs pair, smooth, and then all four tables with the joint rank of up and down (top and bottom can be partners only if rank 1 of both shares a doublet)."""
import json, sys
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13197_ring as A
import toe_pass13202_sextic as B
P = F.P; up = lambda m: (0,) + tuple(m)
def member(sh, W, T, sup, rng, r=None):
    lam = {T[i]: int(rng.integers(1, P)) for i in sup}; r = r or A.R(0, sh, 1); ad = lambda a, b: tuple(x + y for x, y in zip(a, b)); par = [(p, m) for p in r.A for m in r.A[p]]; rows = []
    for i in range(1, 5):
        for t in B.B3[(W - sh + i) % 5]:
            v = np.zeros(len(par), np.int64)
            for n, ((a, b), m) in enumerate(par):
                if i in (a, b): k = list(m[1:]); k[(b if i == a else a) - 1] += 1; v[n] = (1 if i == a else -1) * lam.get(ad(k, t), 0) % P
            if v.any(): rows.append(v)
    K = F.null(np.array(rows), len(par)) if rows else np.eye(len(par), dtype=np.int64)
    if not len(K): return None
    x = np.array((rng.integers(1, P, len(K)).astype(object) @ K.astype(object)) % P, np.int64); s = A.R(0, sh, int(rng.integers(1, 1 << 30)))
    for p in s.A: s.A[p] = {m: int(v) for (q, m), v in zip(par, x) if q == p and v}
    z = lambda i: {tuple(int(k == i) for k in range(5)): 1}; c0 = s.c[4]; ms = [m for m in B.B3[sh % 5]]; R0 = [[lam.get(ad(m, t), 0) for m in ms] for t in B.B3[(W - sh) % 5]]; K0 = F.null(np.array(R0, np.int64), len(ms))
    if not len(K0): return None
    y = np.array((rng.integers(1, P, len(K0)).astype(object) @ K0.astype(object)) % P, np.int64); s.c = [F.sum_([F.mul(s.A[i, k], z(k)) if i < k else {m: -v % P for m, v in F.mul(s.A[k, i], z(k)).items()} for k in s.X if k != i]) for i in s.X]; s.c = [{k: v for k, v in f.items() if v} for f in s.c] + [{up(m): int(v) for m, v in zip(ms, y) if v}]
    if W:
        e = tuple(int(k == W - 1) for k in range(4)); qs = [m for m in s.Q if m[0] == 0]; val = {m: lam.get(ad(m[1:], e), 0) for m in qs}; piv = [m for m in qs if val[m]]
        if piv: t = sum(s.Q[m] * val[m] for m in qs if m != piv[-1]) % P; s.Q[piv[-1]] = -t * pow(val[piv[-1]], P - 2, P) % P
    return s, len(K)
def test(sh, h, W, T, sup, rng):
    m = member(sh, W, T, sup, rng)
    if m is None: return "no field"
    r, n = m
    if not all(r.c): return "a cubic is zero"
    if r.dims(3) != [3] * 5: return "families"
    if any(r.dims(7)): return "not smooth"
    s = H.spectrum(r)["higgs"]
    if s[h] != 1 or sum(s) != 2: return "extra pairs"
    return r, n
def tables(r, a, h): t = {k: v[:, :, 0] for k, v in H.tables(r, a, h).items()}; return [F.rank(t[k]) for k in ("up", "neutrino", "down", "lepton")] + [F.rank(np.c_[t["up"], t["down"]])]
if __name__ == "__main__":
    part, npt = int(sys.argv[1]), int(sys.argv[2]); J = [(0, 1, 1), (0, 1, 4)] + [(1, h, a) for h in range(1, 5) for a in range(1, 5) if 2 * a % 5 not in (h, 5 - h)]; J = J[part::npt]; out = {}; rng = np.random.default_rng(1320210 + part)
    for sh, h, a in J:
        W = (h + 2 * sh) % 5; T, o = B.scan(W); u, n = o[:, (a + sh) % 5], o[:, (-3 * a + sh) % 5]; g = np.nonzero((o.max(1) <= 3) & (u >= 2) & (n <= 1))[0]; C, ok = {}, []
        for i in g:
            sup = [k for k in range(len(T)) if i >> k & 1]; x = test(sh, h, W, T, sup, rng)
            if isinstance(x, str): C[x] = C.get(x, 0) + 1; continue
            t = tables(x[0], a, h); ok.append(dict(support=[T[k] for k in sup], tables=t, free=x[1])); C["ok"] = C.get("ok", 0) + 1
        out[str((sh, h, a))] = dict(tried=len(g), result=C, ok=ok); S = {}
        for x in ok: S[str(x["tables"])] = S.get(str(x["tables"]), 0) + 1
        print((sh, h, a), len(g), C, S, flush=True); json.dump(out, open("C:/Users/wiljd/AppData/Local/Temp/fd_%d.json" % part, "w"))
