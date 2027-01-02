"""Pass 13206 A: masses for the lightest up and down quark from a small extra term in F.  F = two knob member + d * (one more monomial).
 output for d = 1e-1, 1e-3: third singular value of the up and down tables, and the largest dangerous couplings udd, QdL (other three doublets), LLe, all divided by the largest coupling of the same table family.  slopes in d."""
import sys, json
import numpy as np
import toe_pass13205_fast as Q
import toe_pass13203_down as D
Z = Q.Z
def member(extra, d, seed, p=30., q=100.):
    r = np.random.default_rng(seed); F = {m: r.normal() * a for m, a in zip(Q.FIX + Q.OPT, (1, 1 / p, q, 1, 1, q, 1))}
    if extra: F[extra] = d * r.normal() * 10
    return Z.M(F, r), r
def look(s, r):
    t = {c: s.tens(c) for c in range(3)}; U = np.array([[sum(a * b * s.F.get(Z.add(m, n), 0) for (_, m), a in zip(t[2][0], x) for (_, n), b in zip(t[1][0], y)) for y in t[1][1]] for x in t[2][1]]); b0, b1 = s.bars(0), s.bars(1); o = dict(bars=[len(b0[1]), len(b1[1])], tens=[len(t[c][1]) for c in range(3)])
    if o["bars"] != [4, 3]: return o
    ix, lam, res = Q.top(s, 0, r); Qd = Z.table(s, t[2], b1, b0, ix, lam); eL = Z.table(s, t[0], b0, b0, ix, lam); ud = Z.table(s, t[1], b1, b1, ix, lam); _, S, V = np.linalg.svd(Qd.reshape(-1, 4)); dn = Qd @ V[0]; lp = np.einsum("eab,a,mb->em", eL, V[0], V[1:]); ll = np.einsum("eab,ma,nb->emn", eL, V[1:], V[1:]); f = lambda A: np.linalg.svd(A, compute_uv=False); u, dd, l = f(U), f(dn), f(lp); y = dd[0]
    o.update(up=(u / u[0]).tolist(), down=(dd / y).tolist(), lep=(l / l[0]).tolist(), QdL=float(abs(Qd @ V[1:].T).max() / y), LLe=float(abs(ll).max() / y), udd=float(abs(ud).max() / y)); return o
if __name__ == "__main__":
    if sys.argv[1] == "join":
        import glob
        r = sum((json.load(open(f)) for f in sorted(glob.glob("C:/Users/wiljd/AppData/Local/Temp/first_[0-9]*.json"))), []); cl = lambda x: "none" if not any(y["bars"] for y in x["rows"].values()) else "extra" if not any(y["n"] for y in x["rows"].values()) else "zero" if max(y.get("mu", 0) + y.get("md", 0) for y in x["rows"].values()) < 1e-9 else "mass"
        for x in r: x["verdict"] = cl(x)
        print(len(r), {k: [x["term"] for x in r if x["verdict"] == k] for k in ("none", "extra", "zero", "mass")}); json.dump(r, open("../data/toe_pass13206_first.json", "w"), indent=1); sys.exit()
    part, parts = int(sys.argv[1]), int(sys.argv[2]); M = D.S.setup(2)[0]; X = [tuple(m) for m in M if tuple(m) not in Q.FIX + Q.OPT]; o = []
    for m in X[part::parts]:
        row = {}
        for d in (1e-1, 1e-3):
            v = []
            for sd in range(2):
                try: v.append(look(*member(m, d, 900 + sd)))
                except (ValueError, IndexError, TypeError, np.linalg.LinAlgError): pass          # a needed space of forms is empty: no such member
            g = [x for x in v if x["bars"] == [4, 3]]; row[d] = dict(n=len(g), bars=[x["bars"] for x in v]); 
            if g: row[d].update(mu=float(np.median([x["up"][2] for x in g])), md=float(np.median([x["down"][2] for x in g])), **{k: float(np.median([x[k] for x in g])) for k in ("udd", "QdL", "LLe")})
        o.append(dict(term=m, rows=row)); print(m, [(d, {k: "%.0e" % x for k, x in r.items() if k not in ("n", "bars")} or r["bars"]) for d, r in row.items()], flush=True); json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/first_%d.json" % part, "w"))
