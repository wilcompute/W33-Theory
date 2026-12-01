"""Pass 12759 add-on: fair CSS decoding for the Golay duel.  Each code is CSS with stabilizer matrix H (rows of C-perp) for both X and Z;
X and Z error components are decoded separately with classical syndrome lookups (weight <= t_c), and each residual is a logical error unless
it lies in C-perp.  Depolarizing per qudit: uniformly random non-identity X^a Z^b.
usage: py -3 analysis/explore_pass12759_cssfair.py"""
import json, math, os, sys, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from qudit_stab import rank_mod
src = open(os.path.join(HERE, "explore_pass12759_round.py"), encoding="utf-8").read()
exec(src.split("# (1)")[0].split("res = {}")[1].replace("rng = np.random.default_rng(12759)", ""), globals())
rng = np.random.default_rng(127591)
G3 = cyclic_gen([2, 0, 1, 2, 1, 1], 11) % 3
G2 = cyclic_gen([1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1], 23) % 2
def css_mc(G, d, tc, ps, N):
    H = nullspace_mod(G, d); n = G.shape[1]; rH = rank_mod(H, d)
    table = {}
    for w in range(tc + 1):
        for supp in itertools.combinations(range(n), w):
            for vals in itertools.product(range(1, d), repeat=w):
                e = np.zeros(n, dtype=np.int64); e[list(supp)] = vals
                table.setdefault(((G @ e) % d).tobytes(), e)   # syndrome of X errors measured by Z-stabilizers... use code C's parity: errors detected by C-perp-orthogonal checks
    paulis = [(a, b) for a in range(d) for b in range(d) if (a, b) != (0, 0)]
    out = []
    for p in ps:
        fail = 0
        for _ in range(N):
            ex = np.zeros(n, dtype=np.int64); ez = np.zeros(n, dtype=np.int64)
            for j in np.nonzero(rng.random(n) < p)[0]:
                a, b = paulis[rng.integers(0, len(paulis))]; ex[j] = a; ez[j] = b
            bad = False
            for e in (ex, ez):
                c = table.get(((G @ e) % d).tobytes())
                if c is None:
                    bad = True; break
                r = (e - c) % d
                if np.any(r) and rank_mod(np.vstack([H, r]), d) > rH:
                    bad = True; break
            fail += bad
        out.append(dict(p=p, P_L=fail / N))
    return out, len(table)
# errors are detected by checks orthogonal to C-perp, i.e. by the rows of G (C = rowspace of G, checks for a C-perp-stabilizer code are G)
ps = [0.02, 0.05, 0.08, 0.11, 0.14, 0.17, 0.20, 0.25, 0.30]
m3, t3 = css_mc(G3, 3, 2, ps, 4000)
m2, t2 = css_mc(G2, 2, 3, ps, 4000)
x3, x2 = crossing(m3), crossing(m2)
print("P_L(p): " + "; ".join(f"p={a['p']}: qutrit {a['P_L']:.4f}, qubit {b['P_L']:.4f}" for a, b in zip(m3, m2)))
print(f"fair CSS pseudo-thresholds: qutrit [[11,1,5]] {x3} (lookup {t3}), qubit [[23,1,7]] {x2} (lookup {t2})")
out = dict(qutrit=dict(mc=m3, pseudo_threshold=x3, table=t3), qubit=dict(mc=m2, pseudo_threshold=x2, table=t2),
           note="separate X/Z classical decoding (complete for the perfect codes: weight <= 2 for ternary [11,6,5], <= 3 for binary [23,12,7])")
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12759_cssfair.json"), "w"), indent=1)
