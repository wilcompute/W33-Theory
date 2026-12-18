"""Pass 12976, part 2: E8 on T^2/Z3.  Twists g0 (centraliser E6 x SU(3)_F), g1 = g0 X, g2 = g0 X^-1, with X = (colour centre of E6) x diag(1,w,w^2) in SU(3)_F.
Question: what are the zero modes of ONE adjoint 248 (4D chiral modes = phase +1 under all three twists)?  Scan: every X of order 3 commuting with g0.
Weights only: E8 roots are built from the standard coordinates; subgroups are recognised by rank/root number of the surviving roots.
Also: the U(1) inside SU(3)_F that acts as 3B; and the Green-Schwarz remnant Z_{N_g}."""
import itertools, json, os
from collections import Counter
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
R = []                                                     # roots x2 (integers)
for i, j in itertools.combinations(range(8), 2):
    for s, t in itertools.product((2, -2), repeat=2):
        v = [0] * 8; v[i], v[j] = s, t; R.append(v)
R += [list(s) for s in itertools.product((1, -1), repeat=8) if np.prod(s) == 1]; R = np.array(R); assert len(R) == 240
IP = R @ R.T // 4                                          # inner products
def comps(idx):
    left, out = set(idx), []
    while left:
        st = [left.pop()]; c = set(st)
        while st:
            r = st.pop(); nb = [s for s in left if IP[r, s] != 0]
            for s in nb: left.discard(s); c.add(s); st.append(s)
        out.append((int(np.linalg.matrix_rank(R[sorted(c)])), sorted(c)))
    return sorted(out, key=lambda t: (-t[0], -len(t[1])))
LAB = {(1, 2): "A1", (2, 6): "A2", (3, 12): "A3", (4, 20): "A4", (5, 30): "A5", (6, 42): "A6", (7, 56): "A7", (8, 72): "A8", (4, 24): "D4", (5, 40): "D5", (6, 60): "D6", (7, 84): "D7", (8, 112): "D8", (6, 72): "E6", (7, 126): "E7", (8, 240): "E8"}
def typ(idx):
    c = comps(idx); rk = sum(a for a, _ in c); return " ".join([LAB[(a, len(b))] for a, b in c] + ([f"U1^{8 - rk}"] if rk < 8 else [])) or "U1^8"
# order-3 elements exp 2 pi i (v/3).r with v in the (self-dual) root lattice: phases = v.r mod 3, v runs over E8/3E8
simple = None                                              # simple roots by a generic height
h = R @ np.array([1000.1, 301.7, 97.3, 31.9, 11.3, 3.77, 1.31, 0.41]); pos = np.where(h > 0)[0]
sums = {tuple(R[a] + R[b]) for a in pos for b in pos if IP[a, b] == -1}; simple = [a for a in pos if tuple(R[a]) not in sums]; assert len(simple) == 8
C = np.linalg.solve(R[simple].T.astype(float), R.T.astype(float)).round().astype(int).T      # roots in simple-root coordinates
G = IP[np.ix_(simple, simple)]                              # Cartan matrix
PH = lambda v: (C @ G @ v) % 3                              # phases for v in simple-root coordinates
rng = np.random.default_rng(0); g0 = None
for v in itertools.product(range(3), repeat=8):
    p = PH(np.array(v))
    if (p == 0).sum() == 78 and typ(np.where(p == 0)[0]) == "E6 A2": g0 = p; break
cs = comps(np.where(g0 == 0)[0]); E6, F3 = cs[0][1], cs[1][1]; M = np.where(g0 == 1)[0]; assert len(M) == 81      # (27,3)
tally = Counter(); ex = {}
V = np.array(list(itertools.product(range(3), repeat=8)))
P_all = (V @ G.T @ C.T) % 3
col = {}
for k in range(len(V)):
    x = P_all[k]; zc = M[x[M] == 0]; g = np.where((g0 == 0) & (x == 0))[0]; key = (typ(g) if len(g) else "U1^8", len(zc)); tally[key] += 1; ex.setdefault(key, k)
res["scan"] = [dict(gauge=a, chiral_zero_modes=n, count=c) for (a, n), c in sorted(tally.items(), key=lambda t: t[0])]
for r in res["scan"]: print(r)
k = ex[("A2 A2 A2 U1^2", 27)]; x = P_all[k]; zc = M[x[M] == 0]; g = np.where((g0 == 0) & (x == 0))[0]; A = [c[1] for c in comps(g)]
def rep(r, a):                                               # 1 if r is charged under the A2 'a'
    return int(any(IP[r, s] != 0 for s in a))
con = Counter(tuple(rep(r, a) for a in A) for r in zc); res["zero_mode_content"] = {str(k): v for k, v in con.items()}
# family index of each trinification block: the SU(3)_F weight (which of the three F3 weights)
Fw = {}
Fs = [s for s in F3]; blocks = {}
for r in zc: blocks.setdefault(tuple(rep(r, a) for a in A), set()).add(tuple(IP[r, s] for s in Fs))
print("content of the 27 surviving modes under the three SU(3)s:", dict(con)); print("SU(3)_F weights per block:", {k: len(v) for k, v in blocks.items()}, " distinct across blocks:", len(set().union(*blocks.values())) == 3)
assert sorted(con) == [(0, 1, 1), (1, 0, 1), (1, 1, 0)] and all(v == 9 for v in con.values()) and all(len(v) == 1 for v in blocks.values()) and len(set().union(*blocks.values())) == 3
# cubic invariant: one mode from each block summing to zero = the E8 coupling <[a,b],c>
S = [tuple(R[r]) for r in zc]; trip = sum(1 for a, b, c in itertools.combinations(range(27), 3) if not (R[zc[a]] + R[zc[b]] + R[zc[c]]).any())
same = sum(1 for a, b, c in itertools.combinations(range(27), 3) if not (R[zc[a]] + R[zc[b]] + R[zc[c]]).any() and len({tuple(rep(zc[t], q) for q in A) for t in (a, b, c)}) < 3)
res["cubic"] = dict(triples=trip, within_fewer_than_three_blocks=same, note="root triples: each has one Q, one Qc, one L (the SU(3)_F epsilon tensor)")
print("root triples a+b+c=0 among the zero modes:", trip, "; triples NOT of the form Q Qc L:", same)
# baryon number as a Cartan generator of SU(3)_F: direction d in span(F3) with charges (0,1,-1) on the three F weights
Fv = {k: next(r for r in zc if tuple(rep(r, a) for a in A) == k) for k in blocks}
projF = lambda r: np.linalg.lstsq(R[F3].T.astype(float), R[r].astype(float), rcond=None)[0] @ R[F3]
w = {k: projF(r) for k, r in Fv.items()}; ks = sorted(w); res["baryon"] = []
for q in itertools.permutations((0, 1, -1)):
    d = np.linalg.lstsq(np.array([w[k] for k in ks]), np.array(q, float), rcond=None)[0]; d = np.linalg.pinv(np.array([w[k] for k in ks])) @ np.array(q, float)
    assert np.allclose([w[k] @ d for k in ks], q)
    ch = Counter(np.round(R @ d, 6).tolist()); res["baryon"].append(dict(charges_on_blocks=dict(zip(map(str, ks), q)), spectrum_on_248_roots={str(a): b for a, b in sorted(ch.items())}))
print("3B as an SU(3)_F Cartan generator; charges 3B over the whole 248:", res["baryon"][0]["spectrum_on_248_roots"])
mx = max(abs(float(a)) for a in res["baryon"][0]["spectrum_on_248_roots"]); res["max_3B_in_248"] = mx
res["kappa"] = dict(higgsing="a vev from one 248 has |3B| <= 2, i.e. B = 1/3 or 2/3: it breaks B completely (kappa = 0); order-3 kappa needs a B = 3 (3B = 9) field",
                    green_schwarz={str(n): f"Z_{n}" for n in (1, 2, 3, 4)}, note="one SU(2)_L instanton violates B by N_g, so a Green-Schwarz-massive U(1)_B leaves Z_{N_g}: kappa = 1/N_g")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12976_e8_family.json"), "w"), indent=1, default=str)
