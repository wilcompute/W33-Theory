"""Pass 13167 A: which laws allow atoms?
A law = closed set H of mirrors inside E6 (one of each type) + one light charge Y blind to H.  Y runs over every direction that is
fixed by being blind to H and to further roots / states of the 27 (a finite list).  Matter = one 27.  Then one field phi, of a kind
found in the 27, takes a value.  Tests, all exact:
 shield  : some matter may not have a mass before phi
 mass    : after phi all charged or coloured matter may have one
 electron: a light particle, neutral to what is left of H, with charge Q
 nucleus : an odd number of light particles that is neutral to H' and has charge; another that has none (neutron)
 change  : the law holds a mirror that turns one light H'-charged particle into another of different charge (stars can burn)
"""
import json, os, sys
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import combinations
from math import gcd
import numpy as np
from toe_pass13165_gates import closure, kind
from clock import labels
from incidence import pentagram, edges
HERE = os.path.dirname(os.path.abspath(__file__))
R = np.array(pentagram()["doubled_E7_roots"], dtype=np.int64); P, C = labels()
ix = {e: i for i, e in enumerate(edges)}
B6 = [ix[e] for e in [(0, 1), (2, 3), (0, 2), (1, 3), (0, 3), (1, 2)]]
A = closure(R); G = A @ R[B6].T // 4                                    # 72 roots as products with six basis roots
M = R[B6] @ R[B6].T // 4; Mi = np.linalg.inv(M)
det = int(round(np.linalg.det(M))); Mi = np.round(Mi * det).astype(int)  # exact: product(u,v) = u Mi v / det
W = C[:, B6].astype(int)
dot = lambda u, v: Fr(int(u @ Mi @ v), det)
RP = [tuple(r) for r in G if next(x for x in r if x) > 0]
rootset = {tuple(r) for r in G}


def null(rows):
    """integer line orthogonal (under Mi) to rows, or None if not a line"""
    N = [[Fr(int(x)) for x in (np.array(r) @ Mi)] for r in rows]; piv = []; r = 0
    for c in range(6):
        p = next((i for i in range(r, len(N)) if N[i][c]), None)
        if p is None: continue
        N[r], N[p] = N[p], N[r]; q = N[r][c]; N[r] = [x / q for x in N[r]]
        for i in range(len(N)):
            if i != r and N[i][c]: f = N[i][c]; N[i] = [a - f * b for a, b in zip(N[i], N[r])]
        piv.append(c); r += 1
    if r != 5: return None
    f = next(c for c in range(6) if c not in piv); v = [Fr(0)] * 6; v[f] = Fr(1)
    for i, c in enumerate(piv): v[c] = -N[i][f]
    m = 1
    for x in v: m = m * x.denominator // gcd(m, x.denominator)
    v = [int(x * m) for x in v]; g = 0
    for x in v: g = gcd(g, x)
    v = [x // g for x in v]; s = next(x for x in v if x)
    return tuple(x if s > 0 else -x for x in v)


rank = lambda rows: int(np.linalg.matrix_rank(np.array(rows))) if len(rows) else 0


def split(H, W0, Q):
    """irreps of H (list of roots) in the 27, as (key, conj key, members, real?)"""
    H = [np.array(h) for h in H]; red = [tuple(int(w @ Mi @ h) // det for h in H) for w in W0]
    ch = [dot(w, Q) if Q is not None else Fr(0) for w in W0]
    byv = defaultdict(list)
    for i, w in enumerate(W0): byv[tuple(w)].append(i)
    left = set(range(len(W0))); out = []
    while left:
        q = [min(left)]; s = set(q)
        for a in q:
            for k, h in enumerate(H):
                b = tuple(W0[a] - red[a][k] * h)
                for j in byv[b]:
                    if j not in s: s.add(j); q.append(j)
        left -= s; m = sorted(s)
        key = (frozenset(red[i] for i in m), ch[m[0]]); con = (frozenset(tuple(-x for x in red[i]) for i in m), -ch[m[0]])
        # pseudo-real if 2 rho . highest weight is odd
        g = np.array([1.0, 2.1**.5, 3.3**.5, 5.7**.5, 7.9**.5, 11.3**.5]); two = sum((h * (1 if h @ g > 0 else -1) for h in H), np.zeros(6, int)) // 2 if H else np.zeros(6, int)
        top = max((int(round(W0[i] @ Mi @ two)) // det for i in m), default=0)
        out.append((key, con, m, top % 2 == 0))
    return out


def light(sp):
    """states that may not have a mass"""
    n = Counter(k for k, *_ in sp); keep = []
    seen = defaultdict(int)
    for k, c, m, real in sp:
        seen[k] += 1
        if k == c: bad = (not real) and n[k] % 2 == 1 and seen[k] == n[k]
        else: bad = seen[k] > n[c]
        if bad: keep.append((k, m))
    return keep


def judge(H, Y):
    W0 = W; sp = split(H, W0, np.array(Y)); L = light(sp)
    if not L: return None
    L = [(k, m) for k, m in L if len(m) > 1 or k[1] != 0]; ids = [i for _, m in L for i in m]
    if not ids: return None
    best = []; span = [np.array(h) for h in H] + [np.array(Y)]; rk = rank(span); done = set()
    for z in range(27):
        kz = next(k for k, c, m, r in sp if z in m)
        if len(kz[0]) == 1 or kz in done: continue
        done.add(kz); ph = W0[z]
        # what phi looks like inside the law
        Hp = [h for h in H if dot(np.array(h), ph) == 0]
        if rk - 1 - rank(Hp) != 1: continue
        # Q in span(H)+Y, orthogonal to phi and H'
        Bs = []
        for v in span:
            if rank(Bs + [v]) > len(Bs): Bs.append(v)
        import sympy as sy
        E = sy.Matrix([[sy.Rational(dot(b, np.array(t)).numerator, dot(b, np.array(t)).denominator) for b in Bs] for t in [ph] + list(Hp)])
        ns = E.nullspace(); assert len(ns) == 1
        c = ns[0]; d = sy.ilcm(*[x.q for x in c]); Q = sum(int(x * d) * b for x, b in zip(c, Bs))
        Ls = W0[ids]; sq = split(Hp, Ls, Q); bad = [m for k, m in light(sq) if len(m) > 1 or k[1] != 0]
        q = [dot(w, Q) for w in Ls]; single = {m[0] for k, c2, m, r in sq if len(m) == 1}; dress = [i for i in range(len(Ls)) if i not in single]
        el = sorted({abs(q[i]) for i in single if q[i] != 0})
        red = {i: tuple(int(Ls[i] @ Mi @ np.array(h)) // det for h in Hp) for i in dress}
        zero = tuple([0] * len(Hp)); S = {(zero, Fr(0))}; odd = set(); steps = {(red[i], q[i]) for i in dress}
        for k in range(1, 6):
            S = {(tuple(a + b for a, b in zip(s, t)), x + y) for s, x in S for t, y in steps}
            if len(S) > 60000: break
            if k % 2: odd |= {x for s, x in S if s == zero}
        chg = False
        by = {tuple(w): i for i, w in enumerate(Ls)}
        for h in H:
            if h in Hp or dot(np.array(h), Q) == 0: continue
            if any(tuple(Ls[i] + np.array(h)) in by and by[tuple(Ls[i] + np.array(h))] in dress for i in dress): chg = True
        u = el[0] if el else max([abs(x) for x in q if x] or [Fr(1)])
        best.append(dict(left=kind(np.round(np.array(Hp) @ np.linalg.inv(1.0 * M) @ R[B6]).astype(int)) if Hp else "none", all_get_mass=not bad, electron=bool(el), charged_nucleus=any(x != 0 for x in odd), neutral_nucleus=Fr(0) in odd,
                         change=chg, charges=sorted({str(abs(x) / u) for x in q}), nuclei=sorted({str(abs(x) / u) for x in odd})[:8], light=len(ids)))
    return dict(light=len(ids), fields=len(L), after=best)


def main():
    # one closed system of each type of rank 1..5, from the ten mirrors or not
    types = {}
    subs = [[]]
    rng = np.random.default_rng(0); RA = np.array(RP); full = {tuple(g): a for g, a in zip(G, A)}
    for n in range(1, 6):
        for s in (combinations(range(10), n)):
            K = closure(R[list(s)]); types.setdefault(kind(K), [tuple(int(v) for v in k @ R[B6].T // 4) for k in K])
    for _ in range(3000):
        s = rng.choice(36, rng.integers(1, 7), replace=False); K = closure(np.array([full[tuple(RA[i])] for i in s])); r = rank(K)
        if r < 6: types.setdefault(kind(K), [tuple(int(v) for v in k @ R[B6].T // 4) for k in K])
    pool = [np.array(v) for v in RP] + [w for w in W]
    out = []
    for t, H in sorted(types.items(), key=lambda z: len(z[1])):
        r = rank(H); need = 5 - r
        if need > 3: continue                                        # rank 1: no confining force of three or more colours; left out
        Hs = [np.array(h) for h in H if next(x for x in h if x) > 0]
        # reduce the pool modulo span(H): project, dedupe lines
        PH = np.array(Hs, float); T = PH @ Mi @ PH.T / det; pj = np.eye(6) - (Mi / det) @ PH.T @ np.linalg.pinv(T) @ PH
        cls = {}
        for v in pool:
            u = v @ pj; n = np.abs(u).max()
            if n < 1e-9: continue
            u = u / u[np.argmax(np.abs(u) > 1e-9)]; cls.setdefault(tuple(np.round(u, 6)), v)
        Ys = set()
        for c in combinations(cls.values(), need):
            y = null(Hs + list(c))
            if y: Ys.add(y)
        res = Counter(); ex = {}
        # same law up to symmetry: fingerprint by charges
        fp = {}
        for y in Ys:
            sp = split(H, W, np.array(y)); f = Counter((len(k[0]), abs(k[1])) for k, *_ in sp); g = max(a for _, a in f) or 1
            for sg in (1,): fp.setdefault(tuple(sorted((a, str(b / g), n) for (a, b), n in f.items())), y)
        for f, y in fp.items():
            j = judge(H, y)
            if j is None: res["no shield"] += 1; continue
            res["shield"] += 1
            for a in j["after"]:
                s = [a["all_get_mass"], a["electron"], a["charged_nucleus"], a["neutral_nucleus"], a["change"]]
                k = sum(1 for _ in __import__("itertools").takewhile(bool, s)); res[f"passes{k}"] += 1
                if all(s): ex.setdefault(json.dumps(a, sort_keys=True), dict(law=t, Y=y, dim=len(H) + r + 1, **a))
        out.append(dict(law=t, rank=r, dim=len(H) + r + 1, light_charges=len(Ys), different=len(fp), counts=dict(res), alive=list(ex.values())))
        print(t, r, len(Ys), len(fp), dict(res), len(ex), flush=True)
        for e in ex.values(): print("    ", e, flush=True)
    json.dump(out, open(HERE + "/../data/toe_pass13167_life.json", "w"), indent=1)


if __name__ == "__main__": main()
