"""Pass 13098: how many of the 7 quark normalisations at the symmetric Tian-Yau point are independent?  Permutation symmetries act on the Z3^3 characters of the Q.
A symmetry maps a one-dimensional character space to another one with the same norm."""
import itertools, json, os
import numpy as np
def orbits():
    import toe_pass13095_swap as T
    W = T.poly({tuple(x): int(max(x) == 3) for x in T.comps(3, 4)}); out = {}
    ch = lambda m: tuple((m[i] - m[4 + i] - m[3] + m[7]) % 3 for i in range(3))
    for c in (0, 1):
        B, R = T.ideal(W, 1, c); A, piv = T.rref(T.dense(B, R)); A0 = A[:len(piv)]; ix = {m: i for i, m in enumerate(B)}; basis = [B[i] for i in range(len(B)) if i not in piv]; chars = {}
        for m in basis: chars[ch(m)] = chars.get(ch(m), 0) + 1
        full = {}
        for m in B: full.setdefault(ch(m), set()).add(m)
        par = {k: k for k in chars}
        def f(k):
            while par[k] != k: k = par[k]
            return k
        used = []
        for p in itertools.permutations(range(4)):
            for sw in (0, 1):
                im = lambda m: tuple((m[4:8] if sw else m[:4])[p[i]] for i in range(4)) + tuple((m[:4] if sw else m[4:8])[p[i]] for i in range(4)) + ((m[9], m[8], m[10]) if sw else m[8:])
                if {im(m) for m in B} != set(B): continue
                q = [ix[im(m)] for m in B]
                if T.rank(np.vstack([A0, A0[:, np.argsort(q)]])) != len(piv): continue
                used.append((p, sw))
                for k in chars:
                    t = {ch(im(m)) for m in full[k]}; assert len(t) == 1; par[f(k)] = f(t.pop())
        o = {}
        for k in chars: o.setdefault(f(k), []).append((k, chars[k]))
        out["lambda" if c == 0 else "Q"] = dict(symmetries=len(used), orbits=[[list(map(str, x)) for x in v] for v in o.values()])
    return out
if __name__ == "__main__":
    o = orbits(); [print(k, v["symmetries"], [len(x) for x in v["orbits"]], v["orbits"]) for k, v in o.items()]
    json.dump(o, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "toe_pass13098_orbits.json"), "w"), indent=1)
