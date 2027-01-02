"""Pass 13204 I: full table of masses and mixings along knobs.  A: all four optional terms up.   B: the two terms with z3 up (z1 z3 z5^2, z3 z4 z5^2).   C: the two terms with z4^3 up (z2 z4^3, z4^3 z5).
 flat = 1: a second stand-in ruler, all monomials of equal length."""
import sys, json
import numpy as np
import toe_pass13204_size as Z
import toe_pass13204_scan as S
K = {"A": (0, 0, 0, 1, 1, 1, 1), "B": (0, 0, 1, 0, 0, 1, 0), "C": (1, 0, 0, 0, 1, 0, 0)}
if __name__ == "__main__":
    part, n, flat = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); ks = [(x[0], float(x[1:])) for x in sys.argv[4:]]; o = []
    if flat: Z.nr = lambda m: 1.
    for i in range(n):
        for a, k in ks:
            x = S.one(1., 100 * part + i, logs=[p * np.log10(k) for p in K[a]]); x.update(knob=a, k=k, flat=flat); o.append(x); print(a, k, {c: float("%.2g" % x[c]) for c in ("ct", "sb", "mutau", "etau", "btau", "Vtb", "Vcb", "Vub", "Vus")}, flush=True); json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/knobs_%d_%d.json" % (flat, part), "w"))
