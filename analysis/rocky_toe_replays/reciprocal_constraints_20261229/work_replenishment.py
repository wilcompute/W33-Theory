"""Exact unit-work injection comparator; independent of initial head battery coherence."""
from fractions import Fraction as Q
import itertools,json,math
cases=[];checks=0
for n in [2,3,4,7]:
 for M in [0,1,3,8]:
  # sector state initial condensate in mode 0; phase-independent injection of local work quantum.
  p={(M,)+(0,)*(n-1):Q(1)}
  seed=Q(M+1,M+n)
  for t in range(1,9):
   q={}
   for v,pr in p.items():
    for j in range(n):
     u=list(v);u[j]+=1;u=tuple(u)
     q[u]=q.get(u,Q(0))+pr*Q(v[j]+1,M+t-1+n);checks+=1
   p=q
   assert sum(p.values())==1
   assert sum(pr*Q(v[0]+1,M+t+n) for v,pr in p.items())==seed
   expected=Q(math.prod(range(M+1,M+t+1)),math.prod(range(M+n,M+n+t)))
   assert p[(M+t,)+(0,)*(n-1)]==expected
   if t==8:cases.append({'modes':n,'seed_M':M,'injections':t,'states':len(p),'uniform_augmented_fraction':str(seed),'all_condensed_probability':str(expected),'expected_condensate_fraction':float(sum(pr*Q(v[0],M+t) for v,pr in p.items()))})
print(json.dumps({'transition_checks':checks,'cases':cases},indent=2))
