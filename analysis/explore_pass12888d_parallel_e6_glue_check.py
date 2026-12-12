r"""Pass 12888d (step 5) -- the parallel sparse E6 cubic (toe_20261211_exceptional_casimir_recovery_bound.e6_sparse:
det Q + det L + det R - tr(QLR)) against the glue-code dictionary of 12885e.
Index i = 9 b + 3 r + c: block b (Q, L, R) with A2 glue classes Q=(1,2,0), L=(0,1,2), R=(2,0,1).
Checks: (1) every nonzero d_ABC has class(A)+class(B)+class(C) = 0 in F3^3 (support inside the <XXX,ZZZ> code space at the
class level); (2) the class-level support is {bbb} u {perm(0,1,2)} = GHZ classes + 27/27bar classes, i.e. the WHOLE code;
(3) class-level signs: det blocks +, QLR orderings all -1 -> symmetric (GHZ - (|1_L>+|2_L>) pattern), whereas the family Yukawa is
the antisymmetric (|1_L>-|2_L>): gauge cubic = symmetric code vector, family cubic = encoded strange state."""
import json, os, itertools, importlib.util
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'toe_20261211_exceptional_casimir_recovery_bound.py')).read()
start = src.index('def e6_sparse():'); body = src[start:]
lines = body.split('\n'); out = [lines[0]]
for ln in lines[1:]:
    if ln.startswith('    support='): break
    out.append(ln)
ns = {'np': np, 'permutations': itertools.permutations, 'product': itertools.product}
exec('\n'.join(out) + '\n    return D\n', ns)
D = ns['e6_sparse']()
cls = {0: np.array([1, 2, 0]), 1: np.array([0, 1, 2]), 2: np.array([2, 0, 1])}
nz = np.argwhere(D)
glue_ok = all(not ((cls[i // 9] + cls[j // 9] + cls[k // 9]) % 3).any() for i, j, k in nz)
class_support = sorted({(int(i) // 9, int(j) // 9, int(k) // 9) for i, j, k in nz})
signs = {}
for i, j, k in nz:
    key = tuple(sorted((i // 9, j // 9, k // 9)))
    signs.setdefault(key, set()).add(int(np.sign(D[i, j, k])))
res = dict(nonzero_entries=int(len(nz)), symmetric=bool(np.array_equal(D, D.transpose(1, 0, 2)) and np.array_equal(D, D.transpose(0, 2, 1))),
           support_satisfies_glue_rule=bool(glue_ok), class_support=class_support,
           class_support_is_full_code=bool(set(class_support) == {(b, b, b) for b in range(3)} | set(itertools.permutations(range(3)))),
           signs_by_class_type={str(k): sorted(v) for k, v in signs.items()},
           reading='gauge cubic: symmetric over the code classes (det blocks + QLR); family cubic: antisymmetric eps = encoded strange state')
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12888d_parallel_e6_glue_check.json'), 'w'), indent=1)
