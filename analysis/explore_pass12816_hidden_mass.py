r"""Pass 12816c -- what sets the hidden SU(3) quark mass M_h in the explicit 3-generation Z3 model.
(1) Anomalous U(1): t = sum over left-chiral states of D*P, projected orthogonal to all non-abelian roots.  Tr Q_A = |t| with
    Q_A = P.t/|t|; Fayet-Iliopoulos term xi = g^2 Tr Q_A M_P^2 / (192 pi^2).  Singlet vevs <S> ~ sqrt(xi).
(2) Mass couplings 3_h 3b_h S1...Sn among N=0 states: n = 1 (cubic, T1T1T1 or UUU) checked exactly with momentum conservation
    and the space-group rule; the leading allowed order sets M_h ~ M_s (<S>/M_s)^(n).
"""
import json, os, sys, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import explore_pass12813_z3orbifold as m
d = json.load(open(os.path.join(ROOT, "data", "explore_pass12813_three_gen.json")))
V = np.array(d["V"]); a1 = np.array(d["a1"]); a3 = np.array(d["a3"]); z = np.zeros(16)
g, u, tw = m.spectrum(V, (a1, a3, z))
states = [(w, 3, "U", None) for w in u]
for n, (s0, s1) in tw.items():
    states += [(w, 1, "T", n) for w in s0] + [(w, 3, "Tosc", n) for w in s1]
roots = g
Rspan = np.linalg.svd(roots, full_matrices=False)[2][:np.linalg.matrix_rank(roots)]
proj_perp = np.eye(16) - Rspan.T @ Rspan
t = sum(D * (proj_perp @ w) for w, D, _, _ in states)
TrQA = float(np.linalg.norm(t))
gs2 = 4 * np.pi / 47.25; Mp = 2.435e18; Ms = 10 ** 17.43
xi = gs2 * TrQA * Mp ** 2 / (192 * np.pi ** 2)
S = np.sqrt(xi)
res = dict(anomalous=TrQA > 1e-6, TrQA=TrQA, sqrt_xi_GeV=float(S), eps=float(S / Mp))
# hidden SU(3)
comps = m.components(g); hid3 = [c for c in comps if len(c) == 6 and np.linalg.norm(c[:, :8]) < 1e-6][0]
fr = m.su3_frame(hid3)
lab = lambda w: m.label(w, fr)
trip = [s for s in states if lab(s[0]) == "3"]; atrip = [s for s in states if lab(s[0]) == "3b"]
nonab = [c for c in comps if len(c) > 0]
def singlet(w):
    return all(np.all(np.abs(c @ w) < 1e-6) for c in comps)
sing = [s for s in states if singlet(s[0])]
res.update(n_triplet_weights=len(trip), n_antitriplet_weights=len(atrip), n_singlets=len(sing),
           sectors_triplets=sorted({s[2] for s in trip}), sectors_singlets=sorted({s[2] for s in sing}))
def sg_ok(a, b, c):
    secs = [a[2], b[2], c[2]]
    if all(x == "U" for x in secs): return True
    if all(x == "T" for x in secs):
        fp = [a[3], b[3], c[3]]
        return all((sum(x[i] for x in fp) % 3) == 0 for i in range(3))
    return False
cubic = 0; examples = []
for a in trip:
    for b in atrip:
        need = -(a[0] + b[0])
        for c in sing:
            if np.allclose(c[0], need, atol=1e-6) and sg_ok(a, b, c):
                cubic += 1
                if len(examples) < 3: examples.append([a[2], b[2], c[2]])
res["cubic_mass_terms_N0"] = cubic; res["cubic_examples"] = examples
# minimal number of singlets n such that 3 3b S^n can conserve gauge momentum (necessary condition, ignoring higher-order string rules)
Sw = np.array([s[0] for s in sing]) if sing else np.zeros((0, 16))
def reachable(target, maxn=6):
    frontier = {tuple(np.round(np.zeros(16), 6))}
    for n in range(1, maxn + 1):
        new = set()
        for f in frontier:
            for w in Sw:
                new.add(tuple(np.round(np.array(f) + w, 6)))
        if tuple(np.round(target, 6)) in new: return n
        frontier = set(list(new)[:20000])
    return None
orders = []
for a in trip[:9]:
    for b in atrip[:9]:
        r_ = reachable(-(a[0] + b[0]), 5)
        if r_: orders.append(r_)
res["min_singlet_order_momentum_only"] = min(orders) if orders else None
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12816_hidden_mass.json"), "w"), indent=1, default=str)
