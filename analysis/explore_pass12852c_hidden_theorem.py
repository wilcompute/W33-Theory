r"""Pass 12852c -- toward the theorem 'k_Y = 4/3 from an untwisted generation forces unconfined fractional charge'.
(1) Collect every distinct least-norm visible value k_vis < 4/3 over all untwisted assignments (Q,u,d,L,e) (pass 12849e set).
(2) For each k_vis, hidden completions Y' = v/D with 2|Y'|^2 = 4/3 - k_vis (D the two smallest admissible denominators that
    are multiples of the needed one, v in Z^8 up to signed permutation and E8 sign parity), test charge-centre locking
    (pass 12851b).  Any locked completion would be a loophole (fractional charges confined).
Limits: least-norm visible points only (other rational visible points with larger k_vis give other hidden norms);
hidden vectors with integer coordinates over D (half-integer E8 cosets included via the doubled denominator)."""
import json, os, itertools
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12849e_untwisted_kY_theorem.py')).read().split('res = {}\nfor seed in (1, 2):')[0]
exec(src)
lock_src = open(os.path.join(HERE, 'explore_pass12851b_charge_centre_locking.py')).read().split('# regenerate the candidate list')[0]
exec(lock_src)
a1, a2, b = embedding(1)
# reproduce the candidate lists inside analyse(): copy of its preamble
S = sp.Matrix([list(a1), list(a2), list(b)])
P_ = sp.eye(8) - S.T * (S * S.T).inv() * S
def perp(r): return tuple(P_ * sp.Matrix(list(r)))
def su3(r):
    l = (dot(r, a1), dot(r, a2))
    if l in [(1, 0), (-1, 1), (0, -1)]: return '3'
    if l in [(0, 1), (1, -1), (-1, 0)]: return '3b'
    if l == (0, 0): return '1'
    return 'other'
def su2(r):
    x = dot(r, b); return '2' if abs(x) == 1 else ('1' if x == 0 else 'other')
cls = {}
for r in roots: cls.setdefault((su3(r), su2(r)), set()).add(perp(r))
fields = {'Q': [(('3', '2'), Fr(1, 6)), (('3b', '2'), Fr(-1, 6))], 'u': [(('3b', '1'), Fr(-2, 3)), (('3', '1'), Fr(2, 3))],
          'd': [(('3b', '1'), Fr(1, 3)), (('3', '1'), Fr(-1, 3))], 'L': [(('1', '2'), Fr(-1, 2))], 'e': [(('1', '1'), Fr(1))]}
cand = {f: sorted({(v, y) for rep, y in opts for v in cls.get(rep, ())}, key=str) for f, opts in fields.items()}
cand = {f: [(v, y) for v, y in c if any(x != 0 for x in v)] for f, c in cand.items()}
V = {f: np.array([[float(x) for x in v] for v, _ in cand[f]]) for f in cand}
Yv = {f: np.array([float(y) for _, y in cand[f]]) for f in cand}
vals = {}
order_ = ('Q', 'u', 'd', 'L', 'e')
for idx in itertools.product(*[range(len(cand[f])) for f in order_]):
    M = np.array([V[f][i] for f, i in zip(order_, idx)]); y = np.array([Yv[f][i] for f, i in zip(order_, idx)])
    Y, *_ = np.linalg.lstsq(M, y, rcond=None)
    if np.abs(M @ Y - y).max() > 1e-9: continue
    k = 2 * float(Y @ Y)
    if k < 4 / 3 - 1e-9:
        key = round(k, 9)
        if key not in vals: vals[key] = idx
res = {'distinct_kvis_below_4_3': len(vals)}
exact = {}
for key, idx in vals.items():
    ch = [cand[f][i] for f, i in zip(order_, idx)]
    M = sp.Matrix([list(v) for v, _ in ch]); yv = sp.Matrix([y for _, y in ch]); Ym = M.T * (M * M.T).pinv() * yv
    exact[str(sp.nsimplify(2 * (Ym.T * Ym)[0]))] = key
res['kvis_values'] = sorted(exact, key=lambda s: float(sp.Rational(s)))
print(res, flush=True)
def sq_partitions(n, k, maxpart):
    if k == 0:
        if n == 0: yield ()
        return
    a = min(maxpart, int(n ** 0.5))
    while a >= 0:
        if a * a * k >= n:
            for rest in sq_partitions(n - a * a, k - 1, a): yield (a,) + rest
        a -= 1
per = {}
for ks in res['kvis_values']:
    normsq = (Fr(4, 3) - Fr(ks)) / 2
    base = normsq.denominator
    # smallest D with normsq * D^2 integer
    D0 = next(D for D in range(1, 2000) if (normsq * D * D).denominator == 1)
    total = 0; locked = 0; minq = None
    for D in (D0, 2 * D0):
        t = normsq * D * D
        if t > 2500: continue
        for parts in sq_partitions(int(t), 8, int(t)):
            for flip in (False, True):
                v = list(parts)
                if flip:
                    nz = [i for i in range(8) if v[i]]
                    if not nz: continue
                    v[nz[-1]] = -v[nz[-1]]
                total += 1
                ok, r, zc = locking(v, D)
                if ok: locked += 1
    per[ks] = dict(hidden_norm_sq=str(normsq), D_values=[D0, 2 * D0], completions=total, locked=locked)
    print(ks, per[ks], flush=True)
res['per_kvis'] = per
res['any_locked'] = any(p['locked'] for p in per.values())
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12852c_hidden_theorem.json'), 'w'), indent=1)
print('any locked:', res['any_locked'])
