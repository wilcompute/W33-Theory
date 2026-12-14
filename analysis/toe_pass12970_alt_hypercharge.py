"""Pass 12970 (Claude track): alternative E8 hypercharge embeddings (arXiv:1411.0034 framework) on the flag SU(3)/T^2.
E8 > SU(3)xSU(2)xSU(6): 248 = (8,1,1)+(1,3,1)+(1,1,35)+(3,2,6)+(3b,2,6b)+(3b,1,15)+(3,1,15b)+(1,2,20).  Structure group S(U(1)^6) in SU(6):
line bundles L_a of weight w_a (Dynkin (p,q) on the flag), sum w_a = 0; hypercharge Y_a (sum 0), normalisation sum (2Y_a)^2 ~ 10/3.
Massless Y: sum Y_a w_a = 0 (1411.0034 eq. 3.3).  Net left-handed counts n = -ind(weight), ind(p,q) = pq(p+q)/2:
 (3,2,Y_a): w_a ; (3b,1,Y_a+Y_b): w_a+w_b (a<b) ; (1,2,Y_a+Y_b+Y_c): w_a+w_b+w_c, one representative per complement pair
 (real 20) ; (1,1,Y_a-Y_b): w_a-w_b, one per conjugate pair (real 35).
Conventions fixed by the standard embedding Y = (1/6)x5 + (-5/6): Q, u^c, e^c, d^c, L at 1/6, -2/3 (=(a,6)), 1, 1/3, -1/2.
CHECK: standard Y + any massless flux must give an SU(5)-complete spectrum (n_Q = n_u = n_e, n_d = n_L)."""
import json, os, itertools
from fractions import Fraction as F
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ind = lambda w: w[0] * w[1] * (w[0] + w[1]) / 2
SM = {("32", F(1, 6)): "Q", ("31", F(-2, 3)): "u", ("31", F(1, 3)): "d", ("12", F(-1, 2)): "L", ("11", F(1)): "e"}
def spectrum(Y, W):
    n = {}
    def add(rep, y, w):
        n[(rep, y)] = n.get((rep, y), 0) - ind(w)
    for a in range(6): add("32", Y[a], W[a])
    for a, b in itertools.combinations(range(6), 2): add("31", Y[a] + Y[b], W[a] + W[b])
    seen = set()
    for S in itertools.combinations(range(6), 3):
        C = tuple(sorted(set(range(6)) - set(S)))
        if C in seen: continue
        seen.add(S); ys = sum(Y[i] for i in S); ws = sum((W[i] for i in S), np.zeros(2))
        if ys > 0 or (ys == 0 and S > C): ys, ws = -ys, -ws  # representative with Y <= 0
        add("12", ys, ws)
    for a, b in itertools.combinations(range(6), 2):
        y, w = Y[a] - Y[b], W[a] - W[b]
        if y < 0: y, w = -y, -w
        if y != 0: add("11", y, w)
    return n
def is_sm(n):
    for k, v in n.items():
        if k in SM:
            if abs(v - 3) > 1e-9: return False
        elif abs(v) > 1e-9: return False
    return all(k in n for k in SM)
box = [np.array(w) for w in itertools.product((-1, 0, 1), repeat=2)]
res = {}
# convention check
Ystd = [F(1, 6)] * 5 + [F(-5, 6)]
ok = 0; tot = 0
for Ws in itertools.product(box, repeat=4):
    w5 = -sum(Ws, np.zeros(2)); W = list(Ws) + [w5, np.zeros(2)]
    n = spectrum(Ystd, W); tot += 1
    g = lambda k: n.get(k, 0)
    ok += (g(("32", F(1, 6))) == g(("31", F(-2, 3))) == g(("11", F(1)))) and (g(("31", F(1, 3))) == g(("12", F(-1, 2))))
res["convention_check_SU5_complete_fraction"] = ok / tot
print("standard-embedding SU(5)-completeness:", ok, "/", tot)
# alternative hypercharge vectors: Y_a = k_a/6, sum k = 0, sum k^2 in [28.5, 31.5] (normalisation within 5%), not standard
ks = set()
for k in itertools.product(range(-6, 7), repeat=6):
    if sum(k) == 0 and 28.5 <= sum(x * x for x in k) <= 31.5:
        ks.add(tuple(sorted(k)))
std = tuple(sorted([1] * 5 + [-5]))
alts = [k for k in ks if k != std and k != tuple(sorted([-1] * 5 + [5]))]
res["n_alternative_Y_vectors"] = len(alts)
print("alternative Y vectors:", len(alts), alts)
sols = []
avail = {}
for k in alts:
    Yk = [F(x, 6) for x in k]
    have = dict(Q=F(1, 6) in Yk, u=any(Yk[a] + Yk[b] == F(-2, 3) for a, b in itertools.combinations(range(6), 2)),
                d=any(Yk[a] + Yk[b] == F(1, 3) for a, b in itertools.combinations(range(6), 2)),
                L=any(abs(sum(Yk[i] for i in S)) == F(1, 2) for S in itertools.combinations(range(6), 3)),
                e=any(abs(Yk[a] - Yk[b]) == 1 for a, b in itertools.combinations(range(6), 2)))
    avail[str(k)] = have
res["SM_charge_availability"] = avail
print(avail)
for k in [k for k in alts if all(avail[str(k)].values())]:
    for perm in [k]:
        Y = [F(x, 6) for x in perm]
        # SM charges must be available
        for Ws in itertools.product(box, repeat=5):
            w6 = -sum(Ws, np.zeros(2)); W = list(Ws) + [w6]
            if any(sum(float(Y[a]) * W[a][i] for a in range(6)) != 0 for i in (0, 1)): continue
            if all(np.all(w == 0) for w in W): continue
            n = spectrum(Y, W)
            if is_sm(n): sols.append(dict(Y=[str(y) for y in Y], W=[w.tolist() for w in W]))
        if len(sols) > 50: break
    if len(sols) > 50: break
res["three_family_SM_solutions_found"] = len(sols); res["examples"] = sols[:10]
print("SM solutions:", len(sols)); print(sols[:3])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12970_alt_hypercharge.json"), "w"), indent=1, default=str)
