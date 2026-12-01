r"""Pass 12770 tinkering: the gauge-matter ratio K/J of SM-type vertex codes across primes p and twist directions, and a hardware sketch.
 (a) Are the weighted triorthogonality sums of the sign-bit SM code with c = -w_k zero over the INTEGERS (then the same code works for every prime p,
     cf. Prakash-Ramya's [[15,1,3]]_p family)?
 (b) For p = 3, 5, 7 and twist k = 1..5: weight-3 phase-type logical representatives, distance, and the K/J census
     (J = sum_{i<j} 1/(s_i s_j) / 2, K = 3/2 sum_i 1/s_i^2, s_i = number of X checks a single-site error violates; K/J >= 3, equality iff s equal).
 (c) Hardware sketch: the 2x2-torus Z3 gauge-Higgs model (12 link qutrits, 8 three-body plaquettes) as a Trotter circuit on a trapped-ion qutrit
     processor (Quantinuum prepared a 24-qutrit Z3 toric code in 2025): gate counts per Trotter step.
usage: py -3 analysis/explore_pass12770_tinker.py"""
import json, math, os, sys, itertools, io, contextlib
import numpy as np
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from qudit_stab import rank_mod
src = open(os.path.join(HERE, "explore_pass12764_round.py"), encoding="utf-8").read().split("conv = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12764_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
nullspace_mod, W15 = G["nullspace_mod"], G["W15"]
W = np.array(W15)
res = {}
def integer_tri(G0, L, c):
    rows = list(G0) + [L]; k0 = len(rows) - 1; mx = 0
    for i in range(len(rows)):
        for j in range(i, len(rows)):
            if not (i >= k0 and i == j):
                mx = max(mx, abs(int(np.sum(c * rows[i] * rows[j]))))
            for k in range(j, len(rows)):
                if i >= k0 and j >= k0 and k >= k0:
                    continue
                mx = max(mx, abs(int(np.sum(c * rows[i] * rows[j] * rows[k]))))
    return mx
def nullspace_p(M, p):
    M = M.copy() % p; r, cols = 0, []; M = M.astype(np.int64); n = M.shape[1]
    for col in range(n):
        piv = next((i for i in range(r, M.shape[0]) if M[i, col] % p), None)
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]; M[r] = M[r] * pow(int(M[r, col]), -1, p) % p
        for i in range(M.shape[0]):
            if i != r and M[i, col]:
                M[i] = (M[i] - M[i, col] * M[r]) % p
        cols.append(col); r += 1
    free = [j for j in range(n) if j not in cols]; N = []
    for f in free:
        v = np.zeros(n, dtype=np.int64); v[f] = 1
        for i, col in enumerate(cols):
            v[col] = (-M[i, f]) % p
        N.append(v)
    return np.array(N)
rows = []
for k in range(5):
    others = [a for a in range(5) if a != k]
    G0 = ((1 - W[:, others].T) // 2); L = np.ones(15, dtype=np.int64); cint = -W[:, k]
    mx = integer_tri(G0, L, cint)
    for p in (3, 5, 7):
        c = cint % p; SX = (G0 * c) % p; LX = (L * c) % p
        K = nullspace_p(SX, p)
        # weight-3 vectors v with SX v = 0 and LX.v != 0 (phase-type logical errors), by direct enumeration
        ks = []; cnt = 0
        for supp in itertools.combinations(range(15), 3):
            sub = SX[:, supp]
            for vals in itertools.product(range(1, p), repeat=3):
                v = np.array(vals)
                if (sub @ v % p).any():
                    continue
                if int(LX[list(supp)] @ v) % p == 0:
                    continue
                cnt += 1
                s = [int((SX[:, j] % p != 0).sum()) for j in supp]
                J = sum(Fraction(1, s[a] * s[b]) for a, b in itertools.combinations(range(3), 2)) / 2
                Kc = Fraction(3, 2) * sum(Fraction(1, x * x) for x in s)
                ks.append(Kc / J)
        low = None
        for w in (1, 2):
            for supp in itertools.combinations(range(15), w):
                for vals in itertools.product(range(1, p), repeat=w):
                    v = np.array(vals)
                    if not (SX[:, supp] @ v % p).any() and int(LX[list(supp)] @ v) % p:
                        low = w
        census = {str(x): ks.count(x) for x in sorted(set(ks))}
        rows.append(dict(twist=f"w{k+1}", p=p, integer_tri_max=mx, weight3_logicals=cnt, lower_weight_logical=low, KJ_census=census,
                         min_KJ=float(min(ks)) if ks else None))
        print(f"(b) twist w{k+1}, p={p}: integer triorthogonality max |sum| = {mx}; weight-3 phase logicals {cnt}; lower-weight logical: {low}; "
              f"K/J census {census}", flush=True)
res["census"] = rows
# (c) hardware sketch
res["hardware"] = dict(qutrits=12, plaquettes=8, per_trotter_step=dict(three_body_diagonal=8, single_qutrit_diagonal=12, single_qutrit_shift_rotations=12),
                       note="unitary-gauge 2x2 torus: K term = 8 three-qutrit diagonal phase gates (each ~2-3 two-qutrit entanglers), J term = 12 single-qutrit "
                            "phases, h term = 12 single-qutrit X+X^dag rotations; twisted-boundary gap measurable by preparing the ground state with and "
                            "without a seam phase")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12770_tinker.json"), "w"), indent=1, default=str)
