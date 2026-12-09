r"""Pass 12813e -- which heterotic Z_N orbifold sectors can host e^c with k_Y = 4/3, and which carry moduli thresholds.

Sector k (twist theta^k) has vacuum shift delta_c = (1/2) sum_i eta_i (1 - eta_i), eta_i = frac(k v_i).  Massless left
movers satisfy (p + V_k)^2 = 2(1 - delta_c) - 2 N_osc, so the largest weight norm is 2(1 - delta_c), and an e^c (y = 1)
in that sector requires k_Y >= 1/(1 - delta_c).  Sectors with a fixed plane (some k v_i integer) are N=2 sectors: they
give the moduli-dependent Dixon-Kaplunovsky-Louis thresholds that can close the string-unification gap.
"""
import json, os
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
twists = {"Z3": (1, 1, -2, 3), "Z4": (1, 1, -2, 4), "Z6-I": (1, 1, -2, 6), "Z6-II": (1, 2, -3, 6), "Z7": (1, 2, -4, 7),
          "Z8-I": (1, 2, -3, 8), "Z8-II": (1, 3, -4, 8), "Z12-I": (1, 4, -5, 12), "Z12-II": (1, 5, -6, 12)}
out = {}
for name, (a, b, c, N) in twists.items():
    rows = []
    for k in range(1, N):
        eta = [Fr(k * x, N) % 1 for x in (a, b, c)]
        dc = sum(e * (1 - e) for e in eta) / 2
        nmax = 2 * (1 - dc)
        bound = 1 / (1 - dc)
        n2 = any(e == 0 for e in eta)
        rows.append(dict(k=k, delta_c=str(dc), max_norm=str(nmax), kY_bound_ec=str(bound), kY_bound_float=float(bound), N2_sector=n2,
                         allows_4_3=bound <= Fr(4, 3)))
    out[name] = dict(sectors=rows, any_twisted_sector_allows_4_3=any(r["allows_4_3"] for r in rows),
                     N2_sectors=[r["k"] for r in rows if r["N2_sector"]],
                     allowing_and_N2=[r["k"] for r in rows if r["allows_4_3"] and r["N2_sector"]])
    print(f"{name:7s} sectors allowing e^c at k_Y=4/3: {[r['k'] for r in rows if r['allows_4_3']]}  (bounds {[round(r['kY_bound_float'],3) for r in rows]})  N=2 sectors {out[name]['N2_sectors']}")
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12813_zn_table.json"), "w"), indent=1)
