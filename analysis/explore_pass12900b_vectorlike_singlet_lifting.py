r"""Pass 12900b (step 5) -- singlet spectra of the 45 Bianchi-viable vector-like models: Majorana rescue versus vector-like lifting.
Singlets 1_ij in H^1(X, L_i - L_j) carry U(1)^2 charge e_i - e_j.  In a model with 27bar pairs in families {a,b} (12899c) and none in c:
 * Majorana rescue for nu^c_c (12899a): 27_c 27_c 27b_x 27b_y needs a singlet monomial of charge (e_x - e_c) + (e_y - e_c): at
   lowest order 1_xc 1_yc with x, y in {a, b}  ->  need h^1(L_x - L_c) > 0 for some x in {a,b}.
 * Renormalizable vector-like masses 27_i 27b_j 1_ji (i != j): charge e_i - e_j + e_j - e_i = 0 -> present whenever h^1(L_j - L_i) > 0
   and 1_ji gets a VEV.  F_{27b_j} = mu <27_i>, F_{27_i} = mu^T <27b_j>: a generic mass matrix of size (3+k_i) x k_j is injective on
   the 27b side, forcing <27b_j> = 0 in a supersymmetric vacuum (conflict with the D-flatness that needed 27bar VEVs).
Report bounds (lo, hi) for all six orientations and the resulting compatibility."""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12895a_hidden_wide_search.py')).read().split("stats = []; models = []")[0]
g = {'__file__': os.path.join(HERE, 'explore_pass12895a_hidden_wide_search.py'), '__name__': 'x'}
exec(src, g)
def _find(ns, key, depth=0):
    if key in ns: return ns[key]
    if depth < 4 and isinstance(ns.get('g'), dict): return _find(ns['g'], key, depth + 1)
    raise KeyError(key)
X_cohom = _find(g, 'X_cohom'); found = g['found']
rows = []
for f in found:
    if not f['bianchi_necessary']: continue
    L = [np.array(v, float) for v in f['L']]
    fam = [i for i in range(3) if f['cohom'][i][2] > 0]; c = [i for i in range(3) if i not in fam][0]
    h1 = {}
    for i in range(3):
        for j in range(3):
            if i == j: continue
            lo, hi = X_cohom(L[i] - L[j]); h1[f'{i+1}{j+1}'] = (int(lo[1]), int(hi[1]))
    maj = [x for x in fam if h1[f'{x+1}{c+1}'][0] > 0]
    maj_possible = [x for x in fam if h1[f'{x+1}{c+1}'][1] > 0]
    a, b = fam
    lift_forced = {f'27_{a+1} 27b_{b+1} 1_{b+1}{a+1}': h1[f'{b+1}{a+1}'][0] > 0, f'27_{b+1} 27b_{a+1} 1_{a+1}{b+1}': h1[f'{a+1}{b+1}'][0] > 0}
    # singlets used by the Majorana rescue that also lift pairs: 1_xc never lifts an (a,b) pair (wrong charge) -- but
    # 1_xc couples 27_c 27b_x (c has no 27b, but has 3 chiral 27s): mass mixing 27_c with 27b_x
    mix_c = {f'27_{c+1} 27b_{x+1} 1_{x+1}{c+1}': h1[f'{x+1}{c+1}'][0] > 0 for x in fam}
    rows.append(dict(L=f['L'], cohom=f['cohom'], pair_families=[a + 1, b + 1], third=c + 1, h1_singlets=h1,
                     majorana_rescue_forced=[x + 1 for x in maj], majorana_rescue_possible=[x + 1 for x in maj_possible],
                     pair_lifting_forced=lift_forced, rescue_singlet_mixes_27c_with_27b=mix_c))
for r in rows:
    Lr = [np.array(v, float) for v in r['L']]; inv = {}
    for x in r['majorana_rescue_forced']:
        lo, hi = X_cohom(Lr[x - 1] - Lr[r['third'] - 1])
        chi = int(hi[0]) - int(lo[1]) + int(lo[2]) - int(hi[3]) if lo == hi else None
        # per character chi_k = chi/3 (Lefschetz 0); h^1_k >= -chi_k when h^0 = h^3 = 0 -> lower bound on invariant singlets
        inv[x] = (-chi // 3) if (chi is not None and chi % 3 == 0 and lo[0] == 0 and lo[3] == 0) else None
    r['rescue_singlet_invariant_modes'] = inv   # free Z3: Lefschetz number 0, cohomology in one degree splits h/3 per character
    r['rescue_kernel_dim_cover'] = {x: r['cohom'][x - 1][2] - 3 for x in r['majorana_rescue_forced']}
res = dict(models=len(rows),
           rescue_with_cover_kernel=sum(1 for r in rows if any(v > 0 for v in r['rescue_kernel_dim_cover'].values())),
           rescue_invariant_singlet_lower_bounds=sorted({v for r in rows for v in r['rescue_singlet_invariant_modes'].values() if v is not None}),
           rescue_invariant_undetermined=sum(1 for r in rows for v in r['rescue_singlet_invariant_modes'].values() if v is None),
           rescue_kernel_dims=sorted({v for r in rows for v in r['rescue_kernel_dim_cover'].values()}),
           majorana_rescue_forced=sum(1 for r in rows if r['majorana_rescue_forced']),
           majorana_rescue_possible=sum(1 for r in rows if r['majorana_rescue_possible']),
           any_pair_lifting_forced=sum(1 for r in rows if any(r['pair_lifting_forced'].values())),
           rescue_singlet_always_mixes=sum(1 for r in rows if r['majorana_rescue_forced'] and
                                           all(r['rescue_singlet_mixes_27c_with_27b'][f'27_{r["third"]} 27b_{x} 1_{x}{r["third"]}'] for x in r['majorana_rescue_forced'])),
           rows=rows)
res['reading'] = ('Majorana rescue needs a VEV of 1_xc (x a pair family, c the third family). The same singlet gives the renormalizable '
                  'coupling 27_c 27b_x <1_xc>, which marries one 27b_x to a combination of the chiral 27_c (+ its 27_x partners): '
                  'F_{27_c} = <1_xc> <27b_x> != 0 unless <27b_x> lies in the kernel; so the Majorana-rescue singlet and the D-flat 27bar '
                  'VEV are in F-term tension at renormalizable order (SUSY limit). '
                  'The F-term F_{27_c} = lambda(<1_xc>) <27b_x> maps k_x 27bar modes to the 3 chiral 27_c modes (cover), so a 27bar VEV '
                  'compatible with the rescue singlet needs k_x > 3 (cover kernel dim >= k_x - 3); see rescue_kernel_dims. On the quotient '
                  'the counts are divided by the Z3 action (equivariant count not computed). In all 45 models k_x = 3 exactly: lambda(s) is a square 3x3 matrix linear in the rescue-singlet '
                  'VEV s, so for generic s <27b_x> = 0 is forced; compatibility requires s on the cubic determinantal hypersurface '
                  'det lambda(s) = 0 (codimension one in the h^1(L_x - L_c)-dimensional singlet space) with <27b_x> along the kernel. '
                  'The coupling lambda itself (a 3-point cohomology product) is not computed.')
print(json.dumps({k: v for k, v in res.items() if k != 'rows'}, indent=1)); print(json.dumps(rows[0], default=str)[:900])
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12900b_vectorlike_singlet_lifting.json'), 'w'), indent=1, default=str)
