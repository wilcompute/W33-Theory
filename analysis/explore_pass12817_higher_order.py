r"""Pass 12817 -- lowest-order hidden-quark mass operators 3_h 3b_h S^n in the explicit three-generation Z3 model.
Selection rules for a superpotential term (Font-Ibanez-Nilles-Quevedo; Kobayashi-Raby-Zhang):
  (a) gauge momentum: sum of all weights = 0 (16-dim, includes every U(1));
  (b) space group: number of twisted fields = 0 mod 3, and sum of fixed-point labels (n1,n3,n5) = 0 mod 3;
  (c) R-charges (H-momentum, per complex plane): sum R = (1,1,1) mod 3, with R(U_i) = e_i, R(T, N=0) = (1/3,1/3,1/3),
      R(T, oscillator alpha^i_{-1/3}) = (1/3,1/3,1/3) - e_i for i = 1,2 and + e_3 for the anti-holomorphic third plane.
Cubic terms of both standard types pass (c).  Search over singlet multisets up to n = 4; plus an all-orders obstruction: pair charges outside the span of singlet charges.
"""
import json, os, sys, itertools
from collections import Counter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import explore_pass12813_z3orbifold as m
d = json.load(open(os.path.join(ROOT, "data", "explore_pass12813_three_gen.json")))
V = np.array(d["V"]); a1 = np.array(d["a1"]); a3 = np.array(d["a3"]); z = np.zeros(16)
g, u, tw = m.spectrum(V, (a1, a3, z))
comps = m.components(g)
third = np.array([1 / 3] * 3)
fields = []   # (weight, R, twisted?, fixed point)
for w in u:
    for i in range(3):
        R = np.zeros(3); R[i] = 1; fields.append((w, R, 0, (0, 0, 0)))
for n, (s0, s1) in tw.items():
    for w in s0: fields.append((w, third.copy(), 1, n))
    for w in s1:
        for i in range(3):
            R = third.copy(); R[i] += (-1 if i < 2 else 1); fields.append((w, R, 1, n))
hid3 = [c for c in comps if len(c) == 6 and np.linalg.norm(c[:, :8]) < 1e-6][0]
fr = m.su3_frame(hid3)
def lab(w): return m.label(w, fr)
def is_singlet(w): return all(np.all(np.abs(c @ w) < 1e-6) for c in comps)
trip = [f for f in fields if lab(f[0]) == "3"]; atrip = [f for f in fields if lab(f[0]) == "3b"]
sing = [f for f in fields if is_singlet(f[0])]
# deduplicate singlets by (weight, R, twisted, fp)
def key(f): return (tuple(np.round(f[0], 6)), tuple(np.round(f[1], 6)), f[2], f[3])
sing = list({key(f): f for f in sing}.values())
def allowed(fs):
    if np.max(np.abs(sum(f[0] for f in fs))) > 1e-6: return False
    if sum(f[2] for f in fs) % 3: return False
    for i in range(3):
        if sum(f[3][i] for f in fs if f[2]) % 3: return False
    Rs = sum(f[1] for f in fs)
    return bool(np.all(np.abs((Rs - 1) / 3 - np.round((Rs - 1) / 3)) < 1e-6))
res = dict(n_singlets=len(sing), n_trip=len(trip), n_atrip=len(atrip))
found = {}
pairs = [(a, b) for a in trip for b in atrip]
for n in range(0, 5):
    hits = 0; ex = None
    for combo in itertools.combinations_with_replacement(range(len(sing)), n):
        S = [sing[i] for i in combo]
        sw = sum((f[0] for f in S), np.zeros(16))
        for a, b in pairs:
            if np.max(np.abs(a[0] + b[0] + sw)) > 1e-6: continue
            if allowed([a, b] + S):
                hits += 1
                if ex is None: ex = dict(trip=key(a)[2:], atrip=key(b)[2:], singlets=[key(f)[2:] for f in S])
    found[n] = dict(count=hits, example=ex)
    print("n =", n, "allowed 3 3b S^n terms:", hits, ex, flush=True)
    if hits: break
res["by_order"] = found
Sw = np.array([f[0] for f in sing]); rS = int(np.linalg.matrix_rank(Sw))
outside = sum(int(np.linalg.matrix_rank(np.vstack([Sw, a[0] + b[0]])) > rS) for a, b in pairs)
res["singlet_charge_rank"] = rS; res["pairs_outside_singlet_span_all_orders"] = outside; res["pairs_total"] = len(pairs)
res["lowest_order"] = next((n for n, v in found.items() if v["count"]), None)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12817_higher_order.json"), "w"), indent=1, default=str)
print(json.dumps({k: res[k] for k in ("n_singlets", "n_trip", "n_atrip", "lowest_order", "singlet_charge_rank", "pairs_outside_singlet_span_all_orders", "pairs_total")}))
