"""Pass 13168 E: one test for life instead of five.  How many bits can the matter of a law keep, read from afar, and rewrite?
A sign = a bundle of up to k light particles, neutral to every force that ties, at rest (all its matter may have a mass after the field), told apart from afar by
its charge under light, and joined to other signs by carriers of the law.  Bits(k) = log2(number of charges in the largest joined set).  No word about electrons, protons or odd numbers.
For every law of toe_pass13167_life plus those with a single mirror."""
import json, sys
from collections import Counter
from itertools import combinations
import numpy as np, sympy as sy
from toe_pass13167_life import *


def bits(H, Y, K=6):
    sp = split(H, W, np.array(Y)); L = [(k, m) for k, m in light(sp) if len(m) > 1 or k[1] != 0]; ids = [i for _, m in L for i in m]
    if not ids: return []
    span = [np.array(h) for h in H] + [np.array(Y)]; rk = rank(span); done = set(); out = []
    for z in range(27):
        kz = next(k for k, c, m, r in sp if z in m)
        if len(kz[0]) == 1 or kz in done: continue
        done.add(kz); ph = W[z]; Hp = [h for h in H if dot(np.array(h), ph) == 0]
        if rk - 1 - rank(Hp) != 1: continue
        Bs = []
        for v in span:
            if rank(Bs + [v]) > len(Bs): Bs.append(v)
        q_ = lambda x: sy.Rational(x.numerator, x.denominator)
        c = sy.Matrix([[q_(dot(b, np.array(t))) for b in Bs] for t in [ph] + list(Hp)]).nullspace()[0]; d = sy.ilcm(*[x.q for x in c]); Q = sum(int(x * d) * b for x, b in zip(c, Bs))
        Ls = W[ids]; sq = split(Hp, Ls, Q)
        if any(len(m) > 1 or k[1] != 0 for k, m in light(sq)): continue           # something stays massless: nothing at rest
        q = [dot(w, Q) for w in Ls]; red = [tuple(int(w @ Mi @ np.array(h)) // det for h in Hp) for w in Ls]; zero = (0,) * len(Hp)
        jump = {abs(dot(np.array(h), Q)) for h in H if h not in Hp} - {0}
        S = {(zero, Fr(0))}; st = set(zip(red, q)); num = []
        for k in range(1, K + 1):
            S = {(tuple(a + b for a, b in zip(s, t)), x + y) for s, x in S for t, y in st}
            c = {x for s, x in S if s == zero}
            if jump and c:                                                      # carriers move the charge in steps of jump
                left = set(c); best = 0
                while left:
                    f = [left.pop()]
                    for x in f:
                        for j in jump:
                            for y in (x + j, x - j):
                                if y in left: left.remove(y); f.append(y)
                    best = max(best, len(f))
                num.append(best)
            else: num.append(1 if c else 0)
        ties = kind(np.round(np.array(Hp) @ np.linalg.inv(1.0 * M) @ R[B6]).astype(int)) if Hp else "none"
        free = [k for k, c2, m, r in sq if len(m) == 1 and k[1] != 0]; chg = {abs(a) for a in q if a}; u = min(chg) if chg else Fr(1)
        out.append(dict(ties=ties, charges=sorted({str(a / u) for a in chg}), signs=num, bits=float(np.log2(max(num[K - 1], 1))), light=len(ids)))
    return out


def main(only=None):
    types = {}; full = {tuple(g): a for g, a in zip(G, A)}
    for n in range(1, 6):
        for s in combinations(range(10), n):
            K = closure(R[list(s)]); types.setdefault(kind(K), [tuple(int(v) for v in k @ R[B6].T // 4) for k in K])
    pool = [np.array(v) for v in RP] + [w for w in W]; res = []
    for t, H in sorted(types.items(), key=lambda z: len(z[1])):
        need = 5 - rank(H); Hs = [np.array(h) for h in H if next(x for x in h if x) > 0]; PH = np.array(Hs, float); T = PH @ Mi @ PH.T / det; pj = np.eye(6) - (Mi / det) @ PH.T @ np.linalg.pinv(T) @ PH; cls = {}
        for v in pool:
            u = v @ pj
            if np.abs(u).max() < 1e-9: continue
            u = u / u[np.argmax(np.abs(u) > 1e-9)]; cls.setdefault(tuple(np.round(u, 6)), v)
        C_ = list(combinations(cls.values(), need)); r = np.random.default_rng(0); note = "all"
        if len(C_) > 9000: C_ = [C_[i] for i in r.choice(len(C_), 9000, replace=False)]; note = "9000 at random"
        fp = {}
        for y in {null(Hs + list(c)) for c in C_} - {None}:
            f = Counter((len(k[0]), abs(k[1])) for k, *_ in split(H, W, np.array(y))); g = max(a for _, a in f) or 1; fp.setdefault(tuple(sorted((a, str(b / g), n) for (a, b), n in f.items())), y)
        for y in fp.values():
            for b in bits(H, y): res.append(dict(law=t, carriers=len(H) + 1 + rank(H), Y=y, choice=note, **b))
        print(t, len(fp), note, sum(x["law"] == t for x in res), flush=True)
    json.dump(res, open(HERE + "/../data/toe_pass13168_store.json", "w"), indent=1); return res


if __name__ == "__main__":
    r = main(); seen = set()
    for x in sorted(r, key=lambda x: -x["bits"] / x["carriers"]):
        k = (x["law"], x["ties"], tuple(x["charges"]), tuple(x["signs"]))
        if k in seen: continue
        seen.add(k); print(x["law"], x["carriers"], "ties", x["ties"], x["charges"], x["signs"], round(x["bits"], 2), round(x["bits"] / x["carriers"], 3))
