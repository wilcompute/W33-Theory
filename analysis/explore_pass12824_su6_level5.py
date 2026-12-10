r"""Pass 12824 -- can the SU(6)_5 hypercolor (the only level-one route to k_Y = 4/3, DFM Table 6.27) be built in a
heterotic string?  Budget after level-one SU(3)xSU(2)xU(1)_Y: internal left-moving c = 22 - 4 = 18, rank 22 - 4 = 18.
 (a) central charge c(SU(6)_k) = k*35/(k+6);  (b) diagonal embedding SU(6)_k in k copies of SU(6)_1: rank 5k;
 (c) free fermions: complex fermions in rep R give level 2T(R) (T(6)=1/2) and c = dim R; real reps as Majorana pairs.
     Enumerate all rep multisets with total level 5 and minimal c.
 (d) Same tests for the SM at level two (ratio route k_Y/k_2 = 4/3 with k_2 = k_3 = 2): SU(3)_2 x SU(2)_2 diagonal rank 6.
"""
import itertools, json, os
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
c = lambda k, dim, h: F(k * dim, k + h)
res = {}
res["c_SU6_5"] = str(c(5, 35, 6)); res["c_budget"] = 18
res["diagonal_rank_needed"] = 25; res["diagonal_rank_available"] = 18
# SU(6) complex reps (dim, 2T): 6:1, 15:4, 20 (pseudoreal, realised by 20 complex):6, 21 (sym2):8, 35 (real adjoint, 35 Majorana): level 12/2=6? adj real: Majorana level = T(adj)*... = 6
reps = {"6": (6, 1), "15": (15, 4), "20": (20, 6), "21": (21, 8), "35_majorana": (F(35, 2), 6)}
best = None; sols = []
for counts in itertools.product(range(6), repeat=len(reps)):
    lvl = sum(n * reps[r][1] for n, r in zip(counts, reps)); cc = sum(n * reps[r][0] for n, r in zip(counts, reps))
    if lvl == 5:
        sols.append((cc, {r: n for n, r in zip(counts, reps) if n}))
sols.sort(key=lambda x: x[0])
res["free_fermion_level5_minimal_c"] = [dict(c=str(cc), content=cont) for cc, cont in sols[:4]]
res["free_fermion_fits"] = any(cc <= 18 for cc, _ in sols)
# SM at level two
res["SM_level2"] = dict(c_SU3_2=str(c(2, 8, 3)), c_SU2_2=str(c(2, 3, 2)), diagonal_rank=6,
                        total_c_with_U1=str(c(2, 8, 3) + c(2, 3, 2) + 1), fits_rank_22=True)
res["conclusion"] = ("SU(6)_5 fits by central charge but not by diagonal embedding (rank 25>18) or free fermions "
                     "(min c=21>18): it needs a non-free coset/parafermion sector. SM at level two fits easily.")
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12824_su6_level5.json"), "w"), indent=1)

# ---- integer-charge route: DFM Eq. 6.32 (p = 1):  4 k3 + 3 k2 + 3 kY = 0 mod 12.  With k2 = k3 = k, kY = r k:
def allowed_levels(r, kmax=36):
    return [k for k in range(1, kmax + 1) if (F(4 * k) + 3 * k + 3 * r * k) % 12 == 0]
res["integer_charge_levels_ratio_5_3"] = allowed_levels(F(5, 3))[:6]
res["integer_charge_levels_ratio_4_3"] = allowed_levels(F(4, 3))
res["SM_level12"] = dict(c_SU3_12=str(c(12, 8, 3)), c_SU2_12=str(c(12, 3, 2)), diagonal_rank=36, rank_budget=22)
print({k: res[k] for k in ("integer_charge_levels_ratio_5_3", "integer_charge_levels_ratio_4_3", "SM_level12")})
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12824_su6_level5.json"), "w"), indent=1)
