r"""Pass 12780 (gravity): the other track's finite-field obstruction (2026-12-02f: over F9, 21 of 64 lattice momenta q_i = w^k - w^-k are
isotropic, q.q = 0 with q != 0, so the positive spin-2 stiffness loses rank) is an instance of the Chevalley-Warning theorem: every quadratic
form in >= 3 variables over a finite field has a nontrivial zero.  Check: for fields F_{p^m} containing L-th roots of unity, count nonzero
lattice momenta with q.q = 0 in d = 2 and d = 3 dimensions.  Chevalley-Warning guarantees isotropic VECTORS, but lattice momenta take only the restricted values w^k - w^-k, so whether isotropic
LATTICE momenta exist depends on (field, L): tested here, including ternary fields F9, F27, F81.
usage: py -3 analysis/explore_pass12780_isotropic.py"""
import json, os, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)


class GF:
    """F_{p^m} with a fixed irreducible polynomial; elements as tuples."""
    def __init__(self, p, m, poly):
        self.p, self.m, self.poly = p, m, poly          # poly: monic coefficients low->high, length m+1
    def mul(self, a, b):
        p, m = self.p, self.m; r = [0] * (2 * m - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
        for k in range(2 * m - 2, m - 1, -1):
            c = r[k]
            if c:
                for t in range(m + 1):
                    r[k - m + t] = (r[k - m + t] - c * self.poly[t]) % p
        return tuple(r[:m])
    def add(self, a, b): return tuple((x + y) % self.p for x, y in zip(a, b))
    def sub(self, a, b): return tuple((x - y) % self.p for x, y in zip(a, b))
    def elems(self): return list(itertools.product(range(self.p), repeat=self.m))
    def one(self): return tuple([1] + [0] * (self.m - 1))
    def zero(self): return tuple([0] * self.m)
    def pow(self, a, n):
        r = self.one()
        for _ in range(n): r = self.mul(r, a)
        return r


def primitive_root_of_order(F, L):
    for a in F.elems():
        if a == F.zero(): continue
        if F.pow(a, L) == F.one() and all(F.pow(a, d) != F.one() for d in range(1, L) if L % d == 0):
            return a
    return None


fields = {"F3": (3, 1, [0, 1]), "F7": (7, 1, [0, 1]), "F11": (11, 1, [0, 1]), "F5": (5, 1, [0, 1]), "F13": (13, 1, [0, 1]),
          "F9": (3, 2, [1, 0, 1]), "F27": (3, 3, [1, 2, 0, 1]), "F81": (3, 4, [2, 1, 0, 0, 1])}                     # F9 = F3[i]/(i^2+1)
out = []
for name, (p, m, poly) in fields.items():
    F = GF(p, m, poly); n = p ** m
    for L in [d for d in range(2, 27) if (n - 1) % d == 0]:
        w = primitive_root_of_order(F, L)
        if w is None: continue
        winv = F.pow(w, L - 1)
        qk = [F.sub(F.pow(w, k), F.pow(winv, k)) for k in range(L)]
        sq = [F.mul(x, x) for x in qk]
        for d in (2, 3):
            iso = tot = 0
            for ks in itertools.product(range(L), repeat=d):
                if all(qk[k] == F.zero() for k in ks): continue
                tot += 1; s = F.zero()
                for k in ks: s = F.add(s, sq[k])
                iso += int(s == F.zero())
            minus1_square = any(F.mul(x, x) == F.sub(F.zero(), F.one()) for x in F.elems())
            out.append(dict(field=name, L=L, d=d, isotropic=iso, nonzero_q_modes=tot, minus1_is_square=minus1_square))
            print(f"{name:4s} L={L} d={d}: isotropic nonzero-q momenta {iso}/{tot}   (-1 square: {minus1_square})", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12780_isotropic.json"), "w"), indent=1)
