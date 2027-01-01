"""Pass 13203 A, B: two changes of the recipe, tested with the Higgs-first search of pass 13202.
 pairs: more than one light Higgs pair is allowed (no coloured ones).  the light Higgs is then a mixture, and its sextic F is free inside a space;  every set of monomials with up >= 2 and neutrino <= 1.
 weak: start from the DOWN type Higgs and ask that bottom and tau have no coupling at all at the special point (down = lepton = 0), one Higgs pair, top heavy, neutrino <= 1."""
import json, sys
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13202_fields as D
import toe_pass13202_sextic as B
JOBS = [(0, 1, 1), (0, 1, 4)] + [(1, h, a) for h in range(1, 5) for a in range(1, 5) if 2 * a % 5 not in (h, 5 - h)]
def smooth(sh, W, T, sup, rng):
    m = D.member(sh, W, T, sup, rng)
    if m is None: return None
    r = m[0]
    return r if all(r.c) and r.dims(3) == [3] * 5 and not any(r.dims(7)) else None
def full(r, a, h):
    """tables of every Higgs (vector valued), so that a mixture can be chosen"""
    return H.tables(r, a, h)
def best(t, which, n=40, seed=0):
    """for a mixture x of the Higgs fields: set of rank patterns that occur for random x"""
    g = np.random.default_rng(seed); k = t[which[0]].shape[2]; o = set()
    for _ in range(n if k > 1 else 1): x = g.integers(1, F.P, k).astype(object); o.add(tuple(F.rank(np.array((t[w].astype(object) @ x) % F.P, np.int64)) for w in which))
    return sorted(map(list, o))
def combo(sh, W, T, sup, r, t, h):
    """coordinates of the searched sextic inside the space of Higgs functionals: value of F on the free monomials"""
    return None
if __name__ == "__main__":
    mode, part = sys.argv[1], int(sys.argv[2]); rng = np.random.default_rng(1320300 + part); out = {}
    for sh, h, a in JOBS[part::5]:
        C, ok = {}, []
        if mode == "pairs":
            W = (h + 2 * sh) % 5; T, o = B.scan(W); g = np.nonzero((o.max(1) <= 3) & (o[:, (a + sh) % 5] >= 2) & (o[:, (-3 * a + sh) % 5] <= 1))[0]
        else:
            W = (-h + 2 * sh) % 5; T, o = B.scan(W); g = np.nonzero((o.max(1) <= 3) & (o.max(1) > 0) & (o[:, (a + sh) % 5] == 0) & (o[:, (-3 * a + sh) % 5] == 0))[0]
        for i in g:
            sup = [k for k in range(len(T)) if i >> k & 1]; r = smooth(sh, W, T, sup, rng); key = "torn"
            if r is not None:
                s = H.spectrum(r)["higgs"]; col = s[2 * a % 5] + s[-2 * a % 5] + s[0]; key = "pairs %d coloured %d" % (s[h], col)
                if not col and s[h]: ok.append(dict(support=[T[k] for k in sup], searched=[int(o[i, (a + sh) % 5]), int(o[i, (-3 * a + sh) % 5])], higgs=s, up_nu=best(full(r, a, h), ("up", "neutrino")), down_lepton=best(full(r, a, h), ("down", "lepton"))))
            C[key] = C.get(key, 0) + 1
        out[str((sh, h, a))] = dict(tried=len(g), result=C, ok=ok); S = {}
        for x in ok: k = str((x["higgs"][h], x["searched"], x["up_nu"], x["down_lepton"])); S[k] = S.get(k, 0) + 1
        print(mode, (sh, h, a), len(g), C, S, flush=True); json.dump(out, open("C:/Users/wiljd/AppData/Local/Temp/%s_%d.json" % (mode, part), "w"))
