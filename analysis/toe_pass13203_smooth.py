"""Pass 13203 G: is the curved space of a member smooth?  count singular points over small fields, for several random members of the same kind.  a forced singular point shows up every time, an accidental one rarely."""
import sys, json
import numpy as np
import toe_pass13203_bicubic as G
import toe_pass13203_down as D
import toe_pass13203_members as E
def check(s, primes=(7, 11, 13), seeds=6):
    o = []
    for p in primes:
        for m in (D, E): m.P = p
        G.prime(p); n = 0
        for sd in range(seeds):
            try: q, b, v = D.build(s, 2, sd)
            except Exception: continue
            if b is None: continue
            if v.ok(): r = G.smooth(v, p); n += 1; o.append((p, r["points"], r["singular"], r["torn"]))
    for m in (D, E): m.P = 32003
    G.prime(32003); return o
if __name__ == "__main__":
    for s in map(int, sys.argv[1:]): print(s, [m for i, m in enumerate(E.S.setup(2)[0]) if s >> i & 1], check(s), flush=True)
