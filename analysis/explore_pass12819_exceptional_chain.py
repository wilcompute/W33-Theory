r"""Pass 12819 -- one E8 holds both exceptional chains:
   ours      Spin(10) < E6 ,  E6 x SU(3)_fam < E8      (trinification / three families, 248 = (78,1)+(1,8)+(27,3)+(27b,3b))
   parallel  Spin(10) < Spin(12) < E7 ,  Spin(12) x SU(2) < E7,  E7 x SU(2) < E8   (EVI = E7/(Spin12 x SU2), tangent S32 x 2)
Test on the E8 root system: pick SU(2)_q inside SU(3)_fam; its E8 commutant must be E7 and contain our E6; Spin(12) must be
the commutant inside E7 of a second SU(2) and contain the Spin(10) of E6; and the EVI tangent (32,2) must be (16+16b) x 2.
"""
import itertools, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
R = []
for i, j in itertools.combinations(range(8), 2):
    for si in (1, -1):
        for sj in (1, -1):
            v = np.zeros(8); v[i] = si; v[j] = sj; R.append(v)
for s in itertools.product((0.5, -0.5), repeat=8):
    if sum(x < 0 for x in s) % 2 == 0: R.append(np.array(s))
R = np.array(R); assert len(R) == 240
def comm(gens): return R[np.all(np.abs(R @ np.array(gens).T) < 1e-9, axis=1)]
def span_roots(gens):
    G = np.array(gens); P = G.T @ np.linalg.pinv(G.T)
    return R[np.all(np.abs(R @ P - R) < 1e-9, axis=1)]
# SU(3)_fam: A2 with simple roots a, b ; E6 = commutant
a = np.array([0, 0, 0, 0, 0, 1, -1, 0]); b = np.array([0, 0, 0, 0, 0, 0, 1, -1])
su3 = span_roots([a, b]); e6 = comm([a, b])
# SU(2)_q = the A1 of root a (inside SU(3)_fam); E7 = commutant of a
e7 = comm([a])
res = dict(su3_roots=len(su3), e6_roots=len(e6), e7_roots=len(e7),
           e6_inside_e7=bool(all(any(np.allclose(x, y) for y in e7) for x in e6)))
# U(1) inside SU(3)_fam commuting with SU(2)_q: direction a + 2b  (orthogonal to a)
u = a + 2 * b
# Spin(12) x SU(2)': pick a root c in E7 ; Spin(12) = commutant of c in E7 ; require it contains Spin(10) of E6
best = None
for c in e7:
    d6 = e7[np.abs(e7 @ c) < 1e-9]
    if len(d6) != 60: continue
    so10 = e6[np.abs(e6 @ (u)) < 1e-9]          # Spin(10) x U(1) inside E6: roots of E6 orthogonal to the U(1)? test below
    best = c; break
c = best
d6 = e7[np.abs(e7 @ c) < 1e-9]
# Spin(10) < E6 commuting with c and with the E6 U(1): roots of E6 orthogonal to c
so10 = e6[np.abs(e6 @ c) < 1e-9]
res.update(spin12_roots=len(d6), so10_roots=len(so10),
           so10_inside_spin12=bool(all(any(np.allclose(x, y) for y in d6) for x in so10)))
# EVI tangent: E7 roots with c.r = +-1  -> (32,2): 64 roots ; decompose under Spin(10) x U(1)_{E6}
coset = e7[np.abs(np.abs(e7 @ c) - 1) < 1e-9]
# U(1) of Spin(10) x U(1) inside E6: direction in E6 span orthogonal to Spin(10)
E6span = np.linalg.svd(e6, full_matrices=False)[2][:6]
S10span = np.linalg.svd(so10, full_matrices=False)[2][:5]
w = E6span.T @ (np.eye(6) - (E6span @ S10span.T) @ (E6span @ S10span.T).T) ; w = np.linalg.svd(w.T)[2][0] if False else None
q = None
for v in E6span:
    vv = v - S10span.T @ (S10span @ v)
    if np.linalg.norm(vv) > 1e-6: q = vv / np.linalg.norm(vv); break
charges = sorted(set(np.round(coset @ q * np.sqrt(12), 4)))
by_charge = {float(x): int(np.sum(np.abs(coset @ q * np.sqrt(12) - x) < 1e-3)) for x in charges}
res.update(evi_tangent_roots=len(coset), evi_tangent_by_E6_U1_charge=by_charge)
# E8 under E6 x SU(2)_q x U(1)_u : count roots by (in E6?, a-charge, u-charge)
from collections import Counter
cnt = Counter()
for r in R:
    cnt[(round(float(r @ a), 3), round(float(r @ u), 3))] += 1
res["E8_roots_by_(SU2q weight, U1 charge)"] = {f"{k}": v for k, v in sorted(cnt.items())}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12819_exceptional_chain.json"), "w"), indent=1)
