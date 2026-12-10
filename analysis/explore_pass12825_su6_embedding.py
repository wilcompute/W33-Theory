r"""Pass 12825 -- no level-one lattice (Narain) heterotic sector can contain SU(6)_5 alongside the level-one SM.
Left-moving currents of a Narain heterotic string: level-one simply-laced algebras of total rank <= 22; the level-one SM
uses rank 4, leaving 18.  SU(6)_5 would have to sit inside a product of level-one factors with total embedding index 5.
Achievable SU(6) indices per factor (embedding index = Dynkin index ratio):
  SU(N): SU(6) acts on C^N by a rep R (sum of irreps), index sum 2T(R_i): 6->1, 15->4, 20->6, 21->8, 35->12; dim R <= N.
  SO(2n): real rep, index T: (6+6b)->1 (dim12), (15+15b)->4 (30), 20+20->6 (40), 35->6 (35); dim <= 2n.
  E6, E7, E8: index 1 (regular SU(6)); the E's have c = 6, 7, 8 < c(SU(6)_5) anyway for higher index.
Knapsack: total rank <= 18 and total index exactly 5.  Also report the cheapest realisation without the rank cap.
"""
import itertools, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
su_irr = [(6, 1), (15, 4), (20, 6), (21, 8), (35, 12)]
so_irr = [(12, 1), (30, 4), (40, 6), (35, 6)]
def combos(irr, maxdim, maxidx=5):
    out = {}
    def rec(i, dim, idx):
        if idx > maxidx: return
        if idx > 0: out[idx] = min(out.get(idx, 10 ** 9), dim)
        for j in range(i, len(irr)):
            d, x = irr[j]
            if dim + d <= maxdim: rec(j, dim + d, idx + x)
    rec(0, 0, 0)
    return out                         # index -> minimal dimension needed
su = combos(su_irr, 60); so = combos(so_irr, 80)
# per index, cheapest single factor (rank)
factor = {}
for idx, dim in su.items(): factor.setdefault(idx, []).append((f"SU({dim})", dim - 1))
for idx, dim in so.items(): factor.setdefault(idx, []).append((f"SO({max(dim, 12)})", max(dim, 12) // 2))
factor.setdefault(1, []).extend([("E6", 6), ("E7", 7), ("E8", 8)])
best = {i: min(v, key=lambda t: t[1]) for i, v in factor.items()}
# partitions of 5 into factor indices
def partitions(n, m=None):
    m = m or n
    if n == 0: yield []; return
    for k in range(min(n, m), 0, -1):
        for p in partitions(n - k, k): yield [k] + p
rows = []
for p in partitions(5):
    if all(k in best for k in p):
        rk = sum(best[k][1] for k in p)
        rows.append(dict(partition=p, factors=[best[k][0] for k in p], rank=rk, fits_18=rk <= 18))
rows.sort(key=lambda r: r["rank"])
res = dict(cheapest_factor_per_index={str(k): v for k, v in best.items()}, realisations=rows,
           any_fits=any(r["fits_18"] for r in rows), minimal_rank=rows[0]["rank"])
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12825_su6_embedding.json"), "w"), indent=1)
