r"""Pass 12852e -- the confining loophole: visible untwisted configuration with least norm k_vis = 7/6 plus a hidden component
Y' with 2|Y'|^2 = 1/6 gives k_Y = 4/3, and all 8 hidden completions pass charge-centre locking.  Identify for each completion:
the unbroken hidden root system H (type from Cartan matrix), its centre, the hidden root charges, and whether H-singlets are
integer charged (locking); also the visible 7/6 configuration (which roots carry Q, u, d, L, e)."""
import json, os, itertools
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
lock_src = open(os.path.join(HERE, 'explore_pass12851b_charge_centre_locking.py')).read().split('# regenerate the candidate list')[0]
exec(lock_src)
def sq_partitions(n, k, maxpart):
    if k == 0:
        if n == 0: yield ()
        return
    a = min(maxpart, int(n ** 0.5))
    while a >= 0:
        if a * a * k >= n:
            for rest in sq_partitions(n - a * a, k - 1, a): yield (a,) + rest
        a -= 1
def h_type(H):
    pos, simple = components(H)
    S_ = np.array(simple); C = (S_ @ S_.T) // 4
    # connected components of Dynkin diagram and their sizes / root counts
    n = len(simple); seen = set(); comps = []
    for i in range(n):
        if i in seen: continue
        st = [i]; comp = []
        while st:
            x = st.pop()
            if x in seen: continue
            seen.add(x); comp.append(x); st += [y for y in range(n) if C[x][y] == -1]
        comps.append(sorted(comp))
    def name(comp):
        r = len(comp); sub = C[np.ix_(comp, comp)]; deg = [int(sum(1 for y in range(r) if sub[x][y] == -1)) for x in range(r)]
        if max(deg, default=0) <= 2: return 'A%d' % r
        nroots = None
        return {4: 'D4', 5: 'D5', 6: 'E6' if sorted(deg).count(1) == 3 and r == 6 and False else 'D6/E6', 7: 'D7/E7', 8: 'D8/E8'}.get(r, 'D%d' % r)
    return [name(c) for c in comps], len(pos)
out = []
normsq = Fr(1, 12)
for D in (6, 12):
    t = normsq * D * D
    for parts in sq_partitions(int(t), 8, int(t)):
        for flip in (False, True):
            v = list(parts)
            if flip:
                nz = [i for i in range(8) if v[i]]
                if not nz: continue
                v[nz[-1]] = -v[nz[-1]]
            ok, r, zc = locking(v, D)
            q2 = R2 @ np.array(v); H = R2[q2 == 0]
            types, npos = h_type(H)
            charges = sorted({str(Fr(int(abs(x)), 2 * D)) for x in q2 if x})
            out.append(dict(v=v, D=D, locked=ok, hidden_rank=r, centre_order=zc, H_components=types, H_positive_roots=npos,
                            hidden_root_charges=charges))
res = dict(k_vis='7/6', hidden_norm_sq='1/12', completions=out, all_locked=all(o['locked'] for o in out))
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12852e_hidden_confining_loophole.json'), 'w'), indent=1)
