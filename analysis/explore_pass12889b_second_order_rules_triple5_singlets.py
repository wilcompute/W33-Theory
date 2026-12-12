r"""Pass 12889b -- (1) U(1)^2 selection rules for the light-generation mass at second order on the cyclic D-flat ray;
(2) the singlet sector of triple 5 (the second monodromy/mirror class).

(1) Mass term Q_a L_b R_c carries charge e_a + e_b + e_c (mod e1+e2+e3).  Singlets 1_12, 1_23, 1_31 (charges e1-e2, e2-e3,
e3-e1) span the D-flat ray.  List, for every diagonal entry M_aa and Higgs family b, the minimal singlet monomial that
neutralises it: order 1 or 2.  If every diagonal entry is reachable at order <= 2 for some Higgs family, the selection rules
allow det M ~ eps^2 (m1/m2 ~ eps^2) once the first order is protected.
(2) Triple 5 (mirror form {(1,0,2|H), (1,3,-1|0), (-2,-3,-1|-H)}): Ext dims h^1(L_i - L_j) from the Koszul/Kuenneth bounds,
existence of the cyclic charge-balanced singlet triple, as for triple 0."""
import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
e = {1: np.array([1, 0, 0]), 2: np.array([0, 1, 0]), 3: np.array([0, 0, 1])}
def red(v): return tuple(int(x) for x in (v - v.min()))          # modulo (1,1,1)
sing = {'12': e[1] - e[2], '23': e[2] - e[3], '31': e[3] - e[1]}
rules = []
for a in (1, 2, 3):
    for b in (1, 2, 3):
        if b == a: continue
        charge = e[a] + e[b] + e[a]
        best = None
        for order in (1, 2, 3):
            for combo in itertools.combinations_with_replacement(sing, order):
                tot = charge + sum(sing[c] for c in combo)
                if len(set(tot)) == 1: best = (order, combo); break
            if best: break
        rules.append(dict(entry=f'M_{a}{a}', higgs=b, order=best[0], singlets=list(best[1])))
res = dict(second_order_rules=rules,
           every_diagonal_reachable_by_order_le_2=all(any(r['order'] <= 2 for r in rules if r['entry'] == f'M_{a}{a}') for a in (1, 2, 3)))
# (2) triple 5 singlets
src = open(os.path.join(HERE, 'explore_pass12882c_balanced_cohomology_bianchi.py')).read().split('\nrows = []\nfor f in found')[0]
g = {'__file__': os.path.join(HERE, 'explore_pass12882c_balanced_cohomology_bianchi.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, g)
X_cohom = g['X_cohom']
cert = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12882e_balanced_certificate.json')))['certificates']
out = {}
for name, idx in (('triple0', 0), ('triple5', 5)):
    Ls = [np.array(v, float) for v in cert[idx]['L']]
    tab = {}
    for i, j in itertools.permutations(range(3), 2):
        hD, hDm, lo, hi = X_cohom(Ls[i] - Ls[j]); tab[f'{i+1}{j+1}'] = [int(lo[1]), int(hi[1])]
    cyc = [k for k in (('12', '23', '31'), ('21', '32', '13')) if all(tab[s][0] > 0 for s in k)]
    out[name] = dict(L=cert[idx]['L'], h1_bounds=tab, guaranteed_cyclic_D_flat_triples=cyc)
res['singlets'] = out
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12889b_second_order_rules_triple5_singlets.json'), 'w'), indent=1)
