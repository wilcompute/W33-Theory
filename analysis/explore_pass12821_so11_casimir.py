r"""Pass 12821d -- the full 10-exchange Hamiltonian is -(C_so11 - C_so10): global spectrum bound on all 2^32 states.
The 32 one-particle states form the Dirac spinor of so(11) (weights (+-1/2)^5, each once).  Fock space = exterior algebra.
Every irrep's highest weight is a dominant subset-sum weight.  Enumerate all subset sums by dynamic programming (doubled
integer coordinates), evaluate C11(lam) = |lam|^2 + 2 rho.lam, rho = (9/2,7/2,5/2,3/2,1/2), on dominant ones, and count the
multiplicity of the top weight.  Ground needs max C11 with C10 = 0 inside that irrep.
"""
import itertools, json, os
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
W = [tuple(s) for s in itertools.product((1, -1), repeat=5)]          # doubled weights
dp = defaultdict(int); dp[(0, 0, 0, 0, 0)] = 1
for w in W:
    new = defaultdict(int)
    for k, c in dp.items():
        new[k] += c
        new[tuple(a + b for a, b in zip(k, w))] += c
    dp = new
rho2 = (9, 7, 5, 3, 1)
def C(lam2):  # lam2 doubled
    return sum(x * x for x in lam2) / 4 + sum(r * x for r, x in zip(rho2, lam2)) / 2
dom = [(k, c) for k, c in dp.items() if k[0] >= k[1] >= k[2] >= k[3] >= k[4] >= 0]
dom.sort(key=lambda kc: -C(kc[0]))
top = [dict(lam=[x / 2 for x in k], C11=C(k), weight_multiplicity=int(c)) for k, c in dom[:8]]
res = dict(n_distinct_weights=len(dp), total_states=sum(dp.values()), top_dominant=top,
           C11_max=top[0]["C11"], C11_second=top[1]["C11"])
# full-exchange energies: ground -136 (C11=136, C10=0); first excitation candidates: (8) with vector C10=9 -> -127;
# any other irrep has E >= -C11_second
res["E_ground"] = -res["C11_max"]
res["E_first_bound"] = max(-res["C11_max"] + 9, -res["C11_second"])
res["exact_gap"] = res["E_first_bound"] - res["E_ground"]
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12821_so11_casimir.json"), "w"), indent=1)

# ---- rigorous lower bound for every state outside the ground so(11) irrep (8,0,0,0,0):
#      E = -(C11 - C10) >= -C11(lam) + min_{mu interlacing lam} C10(mu)   (B5 -> D5 branching)
rho10 = (8, 6, 4, 2, 0)            # doubled rho of D5 (factor-2 fix after parallel audit d593db5cc)
def C10(mu2):
    return sum(x * x for x in mu2) / 4 + sum(r * x for r, x in zip(rho10, mu2)) / 2
def min_C10(lam2):
    # lam1 >= mu1 >= lam2 >= mu2 >= ... >= lam5 >= |mu5|, same parity class (integer or half-integer)
    rngs = [range(lam2[i + 1], lam2[i] + 1, 2) for i in range(4)] + [range(-lam2[4], lam2[4] + 1, 2)]
    return min(C10(mu) for mu in itertools.product(*rngs))
best = []
for k, c in dom:
    lam = k
    e_low = -C(lam) + min_C10(lam)
    if lam == (16, 0, 0, 0, 0):
        continue   # ground irrep handled exactly: E_l = -136 + l(l+8)
    best.append((e_low, [x / 2 for x in lam]))
best.sort()
res["lowest_bound_outside_ground_irrep"] = dict(E=best[0][0], lam=best[0][1])
res["E_first_excited"] = min(-127.0, best[0][0])
res["exact_gap_rigorous"] = res["E_first_excited"] + 136.0
res["first_excitation_is_vector_of_ground_irrep"] = best[0][0] > -127.0
print(json.dumps({k: res[k] for k in ("lowest_bound_outside_ground_irrep", "E_first_excited", "exact_gap_rigorous", "first_excitation_is_vector_of_ground_irrep")}, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12821_so11_casimir.json"), "w"), indent=1)
