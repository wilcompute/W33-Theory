"""Pass 13200 B: how general, and why.  random versions; for each fourth order coupling: rank on all states, rank on massless states, and the number of EXPLAINED directions.
 explanation (lemma): a dual vector of H2(wedge3 V) is a list of five functionals phi_n.  if every phi_n kills the ideal of the five cubics and the quintic, then  phi(beta(x,y) z) = sum phi_n(beta_n z)  is a mass table entry of z, so it vanishes for massless x, z and every y."""
import json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13198_texture as X
import toe_pass13200_parity as A
P = H.P
def explained(s, c):
    """(dimension of the dual, dimension of the part whose components kill the ideal)"""
    ix, R, p, fr = s.BCC(c); T = list(ix); rows = []
    for n in range(5):
        cc = (c - s.sh[n]) % 5
        for k, f in enumerate(list(s.f) + [s.r.Q]):
            dg, ch = (3, s.sh[k]) if k < 5 else (1, 0)
            for m in s.r.M[dg]:
                if (A.Q.w(m) + ch - cc) % 5 == 0:
                    v = np.zeros(len(T), np.int64)
                    for q, a in f.items(): v[ix[(n, F.add(m, q))]] = a % P
                    rows.append(v)
    return len(fr), len(T) - F.rank(np.concatenate([R[:len(p)], np.array(rows)]))
if __name__ == "__main__":
    part, sec = int(sys.argv[1]), float(sys.argv[2]); g = np.random.default_rng(1300 + part); t0 = time.time(); S = {}; n = 0; seen = set()
    while time.time() - t0 < sec:
        sh = int(g.random() < .7); T, TQ = X.terms(sh); p = g.uniform(.05, .7); drop = {t for t in T if g.random() < p}; r = X.build(sh, drop, 7); key = (sh, tuple(frozenset(c) for c in r.c))
        if key in seen or not all(r.c) or r.dims(3) != [3] * 5: continue
        seen.add(key); h = H.spectrum(r)["higgs"]
        if not any(h[1:]) or sum(r.dims(7)): continue
        for c in (1, 2):
            if h[c] != 1 or h[3 - c]: continue
            for hh in (c, 5 - c):
                for a in range(1, 5):
                    if 2 * a % 5 in (hh, 5 - hh) or time.time() - t0 > sec: continue
                    x = A.study(r, a, hh); s = A.M(r); q = A.charges(a, hh); ex = {k: explained(s, q[v[0]] + q[v[1]] + q[v[2]] + 3 * s.off)[1] for k, v in A.OPS.items()}; n += 1; k = json.dumps([sh, hh, a, x["tables"], x["light"]["Q"], {k: [x[k]["all"], x[k]["light"], ex[k]] for k in A.OPS}]); q_ = S.setdefault(k, [0, len(drop)]); q_[0] += 1
    json.dump(dict(n=n, S=S), open("C:/Users/wiljd/AppData/Local/Temp/wy_%d.json" % part, "w"))
