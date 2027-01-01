"""Pass 13203 J: the members with an extra symmetry: smooth?  and which couplings survive?
 wanted: one Higgs direction among the four doublets so that all couplings of the other three (Q d L, e L L) vanish and u d d = 0: then protons are safe and lepton number is kept."""
import sys, json, ast
import numpy as np
import toe_pass13194_four as F
import toe_pass13203_bicubic as G
import toe_pass13203_down as D
import toe_pass13203_members as E
import toe_pass13203_symm as Y
def smooth(key, primes, seeds=4):
    ee, phi, pw, fw, I = key; n = key_n; o = []
    for p in primes:
        for m in (D, E, Y): m.P = p
        G.prime(p)
        for sd in range(seeds):
            r = np.random.default_rng(sd); q = {m: int(r.integers(1, p)) for m in I}; b = Y.member(q, n, ee, phi, pw, r)
            if b is None: continue
            v = Y.full(b, r)
            if v.ok(): s = G.smooth(v, p); o.append((p, s["singular"], s["torn"]))
    for m in (D, E, Y): m.P = 32003
    G.prime(32003); return o
def couplings(key, seed=3):
    ee, phi, pw, fw, I = key; r = np.random.default_rng(seed); q = {m: int(r.integers(1, D.P)) for m in I}; b = Y.member(q, key_n, ee, phi, pw, r); v = Y.full(b, r); return D.report(None, built=(q, b, v))[0]
if __name__ == "__main__":
    key_n, part, parts = map(int, sys.argv[1:4]); L = []
    import glob
    for f in glob.glob("C:/Users/wiljd/AppData/Local/Temp/symm_%d_*.json" % key_n): L += [(ast.literal_eval(k), v) for k, v in json.load(open(f)).items()]
    out = []
    for key, v in L[part::parts]:
        sm = smooth(key, (7,), 6); ok = any(x[1] == 0 for x in sm)
        if not ok: print(key, v, "always singular", sm[:3], flush=True); out.append(dict(key=str(key), ranks=v, smooth=False)); continue
        r = couplings(key); out.append(dict(key=str(key), ranks=v, smooth=True, singular=sm, spectrum=[r["tens"], r["fives"], r["bars"], r["functional_rank"]], summary=D.summary(r), udd=r["udd"], QdL=r["QdL"], eLL=r["eLL"])); print(key, v, [x[1] for x in sm], out[-1]["spectrum"], out[-1]["summary"], flush=True)
        json.dump(out, open("C:/Users/wiljd/AppData/Local/Temp/symmtest_%d_%d.json" % (key_n, part), "w"))
