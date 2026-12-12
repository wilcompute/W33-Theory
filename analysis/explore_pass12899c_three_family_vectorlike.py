r"""Pass 12899c -- do any of the 45 Bianchi-viable vector-like models carry 27bar pairs in all three families?
12899a: a right-handed Majorana mass for family i (from 27_i 27_i 27b 27b) needs 27bar VEVs in family i, and all three families need it
for no electroweak-scale neutral states to survive.  Count the k_i > 0 pattern (cohomology (0,3+k_i,k_i,0)) over the 288 slope-zero and
45 Bianchi-viable models of 12893d."""
import json, os, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12895a_hidden_wide_search.py')).read().split("stats = []; models = []")[0]
g = {'__file__': os.path.join(HERE, 'explore_pass12895a_hidden_wide_search.py'), '__name__': 'x'}
exec(src, g)
found = g['found']
def nfam(f): return sum(1 for c in f['cohom'] if c[2] > 0)
all_cnt = collections.Counter(nfam(f) for f in found)
bia = [f for f in found if f['bianchi_necessary']]
bia_cnt = collections.Counter(nfam(f) for f in bia)
res = dict(slope_zero_models=len(found), families_with_27bar_pairs_all=dict(all_cnt), bianchi_viable=len(bia),
           families_with_27bar_pairs_bianchi=dict(bia_cnt),
           three_family_examples=[dict(L=f['L'], cohom=f['cohom']) for f in found if nfam(f) == 3][:6])
res['reading'] = ('number of families carrying vector-like (27bar) pairs in the |c1|<=4 models; 12899a needs all three for a '
                  'complete right-handed Majorana sector')
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12899c_three_family_vectorlike.json'), 'w'), indent=1)
