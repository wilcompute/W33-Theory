r"""Pass 12849e -- lower bound on k_Y when Standard-Model multiplets come from the untwisted sector (E8 x E8 roots).
Y is orthogonal to the SU(3) x SU(2) roots (A2 + A1 inside the first E8; this subsystem is unique up to W(E8), checked below by
repeating with a second, randomly chosen embedding).  An untwisted state with root alpha has hypercharge Y.alpha = Y.alpha_perp.
For each SM field type collect the distinct alpha_perp of roots in the right SU(3) x SU(2) representation (conjugates allowed:
this enlarges the candidate set, so the minimum is a valid lower bound), then minimise |Y|^2 exactly (rational least norm)
over all choices.  k_Y = 2|Y|^2.  Cases: (i) Q,u,d,L,e all untwisted; (ii) Q,u,d,L untwisted, e^c anywhere (bound from these four
alone); (iii) subsets, to see which fields force k_Y >= 5/3.
"""
import itertools, json, os, random
from fractions import Fraction as Fr
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
roots = []
for i, j in itertools.combinations(range(8), 2):
    for s1 in (1, -1):
        for s2 in (1, -1):
            v = [0] * 8; v[i] = s1; v[j] = s2; roots.append(tuple(Fr(x) for x in v))
for signs in itertools.product((1, -1), repeat=8):
    if signs.count(-1) % 2 == 0: roots.append(tuple(Fr(s, 2) for s in signs))
assert len(roots) == 240
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
def embedding(seed):
    rnd = random.Random(seed)
    while True:
        a1 = rnd.choice(roots)
        a2 = rnd.choice([r for r in roots if dot(r, a1) == -1])
        bs = [r for r in roots if dot(r, a1) == 0 and dot(r, a2) == 0]
        b = rnd.choice(bs)
        return a1, a2, b
def analyse(a1, a2, b):
    S = sp.Matrix([list(a1), list(a2), list(b)])
    P = sp.eye(8) - S.T * (S * S.T).inv() * S          # projector onto the complement (5-dim)
    def perp(r): return tuple(P * sp.Matrix(list(r)))
    def su3(r):
        l = (dot(r, a1), dot(r, a2))
        if l in [(1, 0), (-1, 1), (0, -1)]: return '3'
        if l in [(0, 1), (1, -1), (-1, 0)]: return '3b'
        if l == (0, 0): return '1'
        return 'other'
    def su2(r):
        x = dot(r, b)
        return '2' if abs(x) == 1 else ('1' if x == 0 else 'other')
    cls = {}
    for r in roots:
        cls.setdefault((su3(r), su2(r)), set()).add(perp(r))
    # field types: (allowed reps, hypercharge for the rep '3'/'2' orientation; conjugate rep has -y)
    fields = {'Q': [(('3', '2'), Fr(1, 6)), (('3b', '2'), Fr(-1, 6))],
              'u': [(('3b', '1'), Fr(-2, 3)), (('3', '1'), Fr(2, 3))],
              'd': [(('3b', '1'), Fr(1, 3)), (('3', '1'), Fr(-1, 3))],
              'L': [(('1', '2'), Fr(-1, 2))],
              'e': [(('1', '1'), Fr(1))]}
    cand = {f: sorted({(v, y) for rep, y in opts for v in cls.get(rep, ())}, key=str) for f, opts in fields.items()}
    # remove alpha_perp = 0 (states uncharged under every complement direction cannot carry nonzero Y)
    cand = {f: [(v, y) for v, y in c if any(x != 0 for x in v)] for f, c in cand.items()}
    sizes = {f: len(c) for f, c in cand.items()}
    import numpy as np
    V = {f: np.array([[float(x) for x in v] for v, _ in cand[f]]) for f in cand}
    Yv = {f: np.array([float(y) for _, y in cand[f]]) for f in cand}
    def exact(choice):
        M = sp.Matrix([list(v) for v, _ in choice]); yv = sp.Matrix([y for _, y in choice])
        Y = M.T * (M * M.T).pinv() * yv
        return sp.nsimplify((Y.T * Y)[0]) if M * Y == yv else None
    out = {}
    for subset in [('Q', 'u', 'd', 'L', 'e'), ('Q', 'u', 'd', 'L'), ('Q', 'u', 'd'), ('Q', 'u'), ('u', 'e'), ('Q', 'L', 'e'), ('u',), ('e',)]:
        best = None; arg = None; count = 0
        for idx in itertools.product(*[range(len(cand[f])) for f in subset]):
            M = np.array([V[f][i] for f, i in zip(subset, idx)]); y = np.array([Yv[f][i] for f, i in zip(subset, idx)])
            Y, *_ = np.linalg.lstsq(M, y, rcond=None); count += 1
            if np.abs(M @ Y - y).max() > 1e-9: continue
            n = float(Y @ Y)
            if best is None or n < best - 1e-12: best, arg = n, idx
        ex = exact([cand[f][i] for f, i in zip(subset, arg)]) if arg is not None else None
        rec = dict(min_kY=str(2 * ex) if ex is not None else None, combos=count)
        if arg is not None:
            ch = [cand[f][i] for f, i in zip(subset, arg)]
            M = sp.Matrix([list(v) for v, _ in ch]); yv = sp.Matrix([y for _, y in ch])
            Ymin = M.T * (M * M.T).pinv() * yv
            rec['argmin'] = {f: dict(alpha_perp=[str(x) for x in v], y=str(y)) for f, (v, y) in zip(subset, ch)}
            rec['Y_min'] = [str(sp.nsimplify(x)) for x in Ymin]
            rec['constraint_rank'] = int(M.rank())
        out['+'.join(subset)] = rec
    return sizes, out
res = {}
for seed in (1, 2):
    a1, a2, b = embedding(seed)
    sizes, out = analyse(a1, a2, b)
    res['embedding_%d' % seed] = dict(candidate_counts=sizes, bounds=out)
    print(seed, sizes, json.dumps(out), flush=True)
res['same_for_both_embeddings'] = all(res['embedding_1']['bounds'][k]['min_kY'] == res['embedding_2']['bounds'][k]['min_kY'] for k in res['embedding_1']['bounds'])
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12849e_untwisted_kY_theorem.json'), 'w'), indent=1)
