"""Compare distance-four code group with both tomotope actions."""
from sympy.combinatorics import PermutationGroup,Permutation
from pathlib import Path
from collections import Counter
import json
p=Path(__file__)
row=next(r for r in json.loads(p.with_name('toe_20261218_logical_six.json').read_text()) if r['index']==14)
def stat(g):
    A=PermutationGroup([Permutation(x) for x in g])
    orders=Counter()
    for x in A.generate_schreier_sims():
        y=x.cyclic_form
        from math import lcm
        orders[lcm(*map(len,y))]+=1
    return dict(order=int(A.order()),orbits=sorted(map(len,A.orbits())),orders=orders,center=int(A.center().order()),derived=int(A.derived_subgroup().order()))
def r(a):return [int(x) for x in Permutation([list(map(lambda i:i-1,t)) for t in a],size=12).array_form]
R=list(map(r,[[(5,10),(6,9),(7,12),(8,11)],[(1,6),(2,5),(3,8),(4,7)],[(5,9),(6,10),(7,11),(8,12)],[(5,8),(6,7),(9,12),(10,11)]]))
M=[R[i]+[12+x for x in R[min(i+int(i==2),3)]] for i in range(3)]+[list(range(12,24))+list(range(12))]
out=dict(code=stat(row['permutations']),monodromy=stat(M))
print(out)
p.with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
