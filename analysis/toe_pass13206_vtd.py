"""Pass 13206 C: the ninth number.  the fit of 13205 used eight numbers and not V_td (top to down).  here: V_td, and with it the matter antimatter number J, as the knobs p and q turn.
 usage: part  ->  Temp/vtd_part.json ;  join -> data"""
import sys, json, glob
import numpy as np
T = "C:/Users/wiljd/AppData/Local/Temp/"; D = "../data/toe_pass13206_vtd.json"; PT = [(1, 1), (1, 10), (1, 100), (1, 1000), (5, 1), (30, 1), (30, 10), (30, 100), (30, 1000), (200, 100)]
def power(p, q): a = np.zeros(7); a[1] = -np.log10(p); a[2] = a[5] = np.log10(q); return a
def point(C, p, q, sd):
    g = np.random.default_rng(7000 + sd).normal(size=800); s = C.member(power(p, q), g); t = C.tables(s); x = C.numbers(t["U"], t["D"], t["E"]); a = np.linalg.svd(t["U"])[0]; b = np.linalg.svd(t["D"])[0]; K = np.abs(a.conj().T @ b)
    return dict(p=p, q=q, seed=sd, Vtd=float(K[0, 2]), Vts=float(K[0, 1]), **{k: float(x[k]) for k in ("J", "sind", "Vus", "Vcb", "Vub", "ct", "sb")})
if __name__ == "__main__":
    if sys.argv[1] == "join":
        r = sum((json.load(open(f)) for f in sorted(glob.glob(T + "vtd_[0-9]*.json"))), []); o = []
        for p, q in PT:
            y = [x for x in r if (x["p"], x["q"]) == (p, q)]
            if y: o.append(dict(p=p, q=q, n=len(y), **{k: float(np.exp(np.median([np.log(abs(x[k]) + 1e-300) for x in y]))) for k in ("Vtd", "Vts", "J", "sind", "Vus", "Vcb", "Vub", "ct", "sb")}, top=max(x["Vtd"] for x in y))); print({k: (v if isinstance(v, int) else "%.2g" % v) for k, v in o[-1].items()})
        json.dump(dict(rows=o, raw=r), open(D, "w"), indent=1)
    else:
        import toe_pass13206_complex as C
        k = int(sys.argv[1]); r = []
        for p, q in PT:
            try: r.append(point(C, p, q, k))
            except (ValueError, IndexError, TypeError, np.linalg.LinAlgError) as e: print(p, q, repr(e)[:60])
            json.dump(r, open(T + "vtd_%d.json" % k, "w"))
