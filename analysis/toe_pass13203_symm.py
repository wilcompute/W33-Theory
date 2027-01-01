"""Pass 13203 I: a further symmetry for the SU(5) recipe on two cubics / Z3: z_i -> root^(e_i) z_i.  every equation must carry a definite weight.
 f_i has weight phi - e_i, the cubics have weights p1, p2, the quartic F has one weight.  first step: which choices still give 3 families, no tear, one light five at most in every channel."""
import sys, json, itertools, collections
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_cubics as Q
import toe_pass13203_members as E
import toe_pass13203_down as D
S = E.S; P = F.P; sl, add, wt, WT = S.sl, S.add, S.wt, S.WT
def member(q, n, e, phi, pw, r):
    """e = weights of z0..z5; slice variables are z1..z5"""
    w, sh = 2, 1; ew = lambda m: sum(a * b for a, b in zip(e[1:], m)) % n; rn = lambda k: r.integers(1, P, k); z = [tuple(int(i == j) for j in range(5)) for i in range(5)]
    def K(d, c, x):
        M = [m for m in sl(d, c) if ew(m) == x % n]; R = np.array([[q.get(add(m, k), 0) for m in M] for k in sl(4 - d, w - c)], np.int64); return M, np.array(F.null(R, len(M)), np.int64).reshape(-1, len(M)) if M else np.zeros((0, 0), np.int64)
    M = [m for m in sl(3, sh) if ew(m) == phi % n]; ix = {m: i for i, m in enumerate(M)}; R, lab, Ks = [], [], [K(2, (sh - WT[i]) % 3, phi - e[i + 1]) for i in range(5)]
    for i in range(5):
        for b in Ks[i][1]:
            v = np.zeros(len(M), np.int64)
            for m, x in zip(Ks[i][0], b): v[ix[add(m, z[i])]] = x
            R.append(v); lab.append((i, b))
    if not R or not M: return None
    N = np.array(F.null(np.array(R).T, len(R)), np.int64).reshape(-1, len(R))
    if not len(N): return None
    y = rn(len(N)) @ N % P; f = [np.zeros(len(Ks[i][0]), np.int64) for i in range(5)]
    for (i, b), a in zip(lab, y): f[i] = (f[i] + a * b) % P
    f = [E.poly(Ks[i][0], f[i]) for i in range(5)]; M0, B0 = K(2, sh, phi - e[0]); f.append(E.poly(M0, rn(len(B0)) @ B0 % P) if len(B0) else {})
    p = []
    for x in pw:
        M3, B3 = K(3, 0, x)
        if not len(B3): return None
        p.append(E.poly(M3, rn(len(B3)) @ B3 % P))
    g = [(a, 2, (sh - t) % 3) for a, t in zip(f, WT + (0,)) if a] + [(a, 3, 0) for a in p if a]; return dict(f=f, p=p, sh=sh, gens=g, sym=(n, tuple(e), phi, tuple(pw)))
def full(b, r):
    """the recipe in six variables, all l terms of the right weight"""
    n, e, phi, pw = b["sym"]; lin0 = np.random.Generator.integers; v = D.V5.__new__(D.V5); W = Q.W; wt6 = Q.wt; E6 = lambda m: sum(a * c for a, c in zip(e, m)) % n; lin = lambda d, c, x: {m: int(r.integers(1, D.P)) for m in D.MO[d] if wt6(m) == c % 3 and E6(m) == x % n}; up = lambda f: {(0,) + m: x for m, x in f.items()}; l = Q.Z(0); sh = b["sh"]; v.lw, v.sh = 0, sh
    h = [None] + [lin(1, sh - W[i], phi - e[i] - e[0]) for i in range(1, 6)]; f = [None] * 7
    for i in range(1, 6): f[i] = Q.plus((1, up(b["f"][i - 1])), (1, Q.mul(l, h[i])))
    f[0] = Q.plus((1, up(b["f"][5])), (1, Q.mul(l, lin(1, sh, phi - 2 * e[0])))); f[6] = l; q = Q.plus((-1, f[0]), *[(-1, Q.mul(Q.Z(i), h[i])) for i in range(1, 6)]); v.f = f; v.g = [Q.Z(i) for i in range(6)] + [q]
    v.p = [Q.plus((1, up(a)), (1, Q.mul(l, lin(2, 0, x - e[0])))) for a, x in zip(b["p"], pw)]; v.db = [0] * 6 + [1]; v.sb = [-w for w in W] + [-sh]; v.ga = -sh; v.dt = 0; return v
def good(b):
    if b is None or E.dim(b["gens"], 2) != [3, 3, 3] or any(E.dim(b["gens"], 7)): return None
    return E.dim(b["gens"], 4)
if __name__ == "__main__":
    n, part, parts = map(int, sys.argv[1:4]); MON = S.setup(2)[0]; r = np.random.default_rng(77 + part); seen = {}; C = collections.Counter(); J = []
    for e in itertools.product(range(n), repeat=5):
        for e0 in range(n):
            ee = (e0,) + e
            if e0 and min(tuple((k + c) % n for k in ee) for c in range(n)) != ee and False: continue
            if e0 == 0 and any(e): J.append(ee)          # a common shift of all weights does nothing
    for ee in J[part::parts]:
        for fw in range(n):
            T = [m for m in MON if sum(a * b for a, b in zip(ee[1:], m)) % n == fw]
            if not T: continue
            for trial in range(6):          # random supports inside the weight class: few monomials first
                k = [1, 2, 3, 4, 6, len(T)][trial]; I = [T[i] for i in r.permutation(len(T))[:k]]; q = {m: int(r.integers(1, P)) for m in I}; rk = [F.rank(np.array([[q.get(add(a, b), 0) for b in sl(2, 2 - c)] for a in sl(2, c)])) for c in range(3)]
                if max(rk) > 3: C["rank"] += 1; continue
                for phi in range(n):
                    for pw in itertools.combinations_with_replacement(range(n), 2):
                        b = member(q, n, ee, phi, pw, r); d4 = good(b); C[str(d4)] += 1
                        if d4 and d4[1] == 0 and d4[2] == 1: seen[str((ee, phi, pw, fw, sorted(I)))] = [rk, d4]
    print(n, part, len(J), C.most_common(8), len(seen), flush=True); json.dump(seen, open("C:/Users/wiljd/AppData/Local/Temp/symm_%d_%d.json" % (n, part), "w"))
