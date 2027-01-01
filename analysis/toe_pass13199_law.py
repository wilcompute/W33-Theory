"""Pass 13199 A: proof that a zero neutrino table leaves at most one heavy up type quark (recipe O(-1) -> O^5 + O(2) -> O(3) on the quintic / Z5).
 every table of Higgs charge h is a linear functional phi on polynomials of degree six, applied to products of two cubics.  if the neutrino table is zero, phi kills every product (cubic of charge L)(cubic of charge N).
 products of monomials are monomials, so phi can only live on the degree six monomials that are NOT such a product.  this list M is finite.  the up table is then the matrix phi(q u), nonzero only where the monomial q u is in M.
 max rank over all phi on M bounds the up rank, with no use of the other numbers of the model.  (conjugate statement: zero lepton table and down rank.)"""
import itertools, json
import numpy as np
import toe_pass13194_four as F
MO = F.MO; w = F.w; P = 32003; S = {d: [m for m in MO[d] if m[0] == 0] for d in (1, 2, 3, 6)}; mul = lambda a, b: tuple(x + y for x, y in zip(a, b))
def charges(sh, a, h): return {k: (v + sh) % 5 for k, v in dict(Q=a, u=h - a, d=-h - a, e=3 * a - h, L=-3 * a, N=h + 3 * a).items()}       # l = z0
def uncovered(x, y, c): C = {mul(p, q) for p in S[3] if w(p) == x for q in S[3] if w(q) == y}; return [m for m in S[6] if w(m) == c and m not in C]
def maxrank(x, y, M, tries=4):
    A, B = [p for p in S[3] if w(p) == x], [q for q in S[3] if w(q) == y]; r = np.random.default_rng(0); F.P = P; return max((F.rank(np.array([[v.get(mul(p, q), 0) for q in B] for p in A])) for v in ({m: int(r.integers(1, P)) for m in M} for _ in range(tries))), default=0)
def forced(m, sh):
    """terms of the five cubics that must be absent for the functional 'coefficient of m' to vanish on the ideal: (k, t) with t a cubic monomial of charge sh - k that divides m"""
    return [(k, t) for k in range(5) for t in S[3] if w(t) == (sh - k) % 5 and all(a >= b for a, b in zip(m, t))]
if __name__ == "__main__":
    o = []
    for sh in range(5):
        for h in range(1, 5):
            for a in range(1, 5):
                if 2 * a % 5 in (h, -h % 5): continue
                q = charges(sh, a, h); M = uncovered(q["L"], q["N"], (h + 2 * sh) % 5); D = uncovered(q["L"], q["e"], (-h + 2 * sh) % 5); o.append(dict(sh=sh, h=h, a=a, M=M, up=maxrank(q["Q"], q["u"], M), lepton_M=len(D), down=maxrank(q["Q"], q["d"], D)))
    for x in o:
        if x["sh"] < 2: print(x["sh"], x["h"], x["a"], "left over", x["M"], "up rank at most", x["up"], "| lepton zero: down at most", x["down"])
    print("bound", max(x["up"] for x in o), max(x["down"] for x in o)); json.dump(o, open("../data/toe_pass13199_law.json", "w"), indent=1)
