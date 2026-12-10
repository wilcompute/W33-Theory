r"""Pass 12823 -- randomised-basis hypercharge search that allows confined / fractionally charged exotics.
Exhaustive DFS (pass 12818) branched over every state with small value sets, so exotics could not carry arbitrary
fractional hypercharge.  Here only SM-type states are ever constrained, with SM values:
   quark doublets (3,2): 1/6 (forced);  (3b,1): -2/3 or 1/3;  (1,2) with no hidden charge: -1/2 or +1/2;
   hidden-trivial singlets: +-1 (e^c) ;
in a random order, greedily, until Y is fully determined (or candidates run out -> minimal-norm completion).  All other
states may take ANY value; the exact net-chiral test then demands exactly 3 MSSM families + vectorlike remainder.
k_Y = 2|Y|^2 exact (Fractions).  Repeated with many random orders per model.
Usage: python ... DUMPS...   (env SAMPLES, KY_OUT)
"""
import json, os, random, sys
from fractions import Fraction as F
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import explore_pass12818_orbifolder_kY as K

def candidates(md, i3, i2):
    st = md["states"]
    def cls(r):
        hid = any(K.nontriv(x) for k, x in enumerate(r) if k not in (i3, i2))
        return r[i3], r[i2], hid
    forced, cand = [], {}
    for m, r, q in st:
        c3, c2, hid = cls(r)
        if hid:
            continue
        if c2 == 2 and abs(c3) == 3:
            forced.append((q, F(1, 6) if c3 == 3 else F(-1, 6)))
        elif abs(c3) == 3 and c2 == 1:
            v = [F(-2, 3), F(1, 3)] if c3 == -3 else [F(2, 3), F(-1, 3)]
            cand.setdefault(q, v)
        elif c3 == 1 and c2 == 2:
            cand.setdefault(q, [F(-1, 2), F(1, 2)])
        elif c3 == 1 and c2 == 1:
            cand.setdefault(q, [F(0), F(0), F(1), F(-1)])     # most singlets are neutral
    return forced, list(cand.items())

PSKIP = float(os.environ.get("PSKIP", "0.5"))

def search(md, samples, rng):
    gens = md["gens"]; n = len(gens)
    if not n: return {}
    f = md["factors"]
    G = [[sum(a * b for a, b in zip(gens[i], gens[j])) for j in range(n)] for i in range(n)]
    out = {}
    for i3 in [i for i, x in enumerate(f) if x == "SU(3)"]:
        for i2 in [i for i, x in enumerate(f) if x == "SU(2)"]:
            forced, cand = candidates(md, i3, i2)
            # quick filter: net quark doublets must be 3
            nQ = sum(m for m, r, q in md["states"] if r[i3] == 3 and r[i2] == 2 and not any(K.nontriv(x) for k, x in enumerate(r) if k not in (i3, i2))) \
               - sum(m for m, r, q in md["states"] if r[i3] == -3 and r[i2] == 2 and not any(K.nontriv(x) for k, x in enumerate(r) if k not in (i3, i2)))
            if nQ != 3: continue
            rows, piv = [], []; ok = True
            for q, y in forced:
                res = K.rref_add(rows, piv, q, y)
                if res is None: ok = False; break
                if res != "dep": rows, piv = res
            if not ok: continue
            seen = set()
            for _ in range(samples):
                R, P = rows, piv
                order = cand[:]; rng.shuffle(order)
                for q, vals in order:
                    if len(P) == n: break
                    if rng.random() < PSKIP:      # leave this state unconstrained (exotic, any charge)
                        continue
                    v = rng.choice(vals)
                    res = K.rref_add(R, P, q, v)
                    if res is None or res == "dep": continue
                    R, P = res
                key = tuple((tuple(r), y) for r, y in R)
                if key in seen: continue
                seen.add(key)
                c = K.solve_min_norm(R, P, n, G)
                net = K.net_spectrum(md["states"], c, i3, i2, f)
                if K.is_three_families(net, i3, i2, len(f)):
                    k = 2 * sum(c[i] * G[i][j] * c[j] for i in range(n) for j in range(n))
                    out[tuple(c)] = k
    return out

if __name__ == "__main__":
    S = int(os.environ.get("SAMPLES", "2000")); rng = random.Random(12823)
    res, hist = [], Counter()
    for p in sys.argv[1:]:
        for md in K.parse_dump(p):
            if "SU(3)" not in md["factors"] or "SU(2)" not in md["factors"]: continue
            sol = search(md, S, rng)
            if sol:
                ks = sorted(set(sol.values()))
                hist.update(str(k) for k in ks)
                res.append(dict(label=md["label"], gauge=md["gauge"], kY=[str(k) for k in ks], kY_min=str(ks[0])))
                print(md["label"], "kY_min", ks[0], "n_solutions", len(sol), flush=True)
    out = os.environ.get("KY_OUT", os.path.join(ROOT, "data", "explore_pass12823_kY_random_basis.json"))
    json.dump(dict(samples_per_model=S, models_with_3_families=len(res), kY_histogram=dict(hist), models=res), open(out, "w"), indent=1)
    print("models", len(res), "min kY overall", min((F(m["kY_min"]) for m in res), default=None))
