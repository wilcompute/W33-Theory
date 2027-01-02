"""Exact ambient cohomology obstruction and singlet-directed support."""
import json,itertools,math
from pathlib import Path
K=json.loads(Path(__file__).with_name('tetra_candidates.json').read_text())['results'][0]['candidates'][0]
def amb(k):
 if -1 in k:return (None,0)
 return sum(x<=-2 for x in k),math.prod(abs(x+1)for x in k)
def check(k):
 a,b=amb(k),amb([x-2 for x in k]);return dict(k=k,ambient=a,shifted=b,H1_upper=(a[1]if a[0]==1 else 0)+(b[1]if b[0]==2 else 0),H2_upper=(a[1]if a[0]==2 else 0)+(b[1]if b[0]==3 else 0))
pairs=[dict(pair=[i,j],**check([x+y for x,y in zip(K[i],K[j])]))for i,j in itertools.combinations(range(5),2)]
singlets=[dict(char=[i,j],**check([x-y for x,y in zip(K[i],K[j])]))for i,j in itertools.permutations(range(5),2)]
allowed=[x['char']for x in singlets if x['H1_upper']]
# Down charge deficit requires positive charges 2 and 3, but no such positive
# label exists in any candidate singlet; all perturbative VEV monomials fail.
assert all(i not in (2,3)for i,j in allowed)
hd=next(x for x in pairs if x['pair']==[2,3]);assert hd['H1_upper']==hd['H2_upper']==0
print(json.dumps(dict(K=K,pairs=pairs,singlet_upper_support=allowed,absent_positive_labels=[2,3],desired_Hd_absent=True,matching_pair_Hd_down_all_orders_forbidden_by_available_singlet_charge_upper_bound=True),indent=2))
