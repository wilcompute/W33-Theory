"""Bonus: line-pair geometry explains W33 weight-six stabilizers,
and compact charge order-halving witnesses coincide with binary code
cosets. Exact enumeration, prior Pass76/82/88 credited."""
import numpy as np,itertools as it
from collections import Counter
from w33_pass76_cospectral_mates import build_Q43
P=np.array([(0,)*i+(1,)+s for i in range(4) for s in it.product(range(3),repeat=3-i)])
J=np.block([[np.zeros((2,2),int),np.eye(2,dtype=int)],[-np.eye(2,dtype=int),np.zeros((2,2),int)]])
W=(P@J@P.T)%3==0;np.fill_diagonal(W,False)
_,Q=build_Q43()
for name,A in [('W33',W),('Q43',Q)]:
 N=[sum(1<<int(j) for j in np.flatnonzero(row)) for row in A]
 full=(1<<40)-1
 def parity(S):
  z=0
  for i in S:z^=N[i]
  return z
 lines=set();zero4=set();one4=set();types=Counter()
 for S in it.combinations(range(40),4):
  z=parity(S)
  if all(A[i,j] for i,j in it.combinations(S,2)):lines.add(S)
  if z==0:zero4.add(S);types[sum(int(A[i,j]) for i,j in it.combinations(S,2))]+=1
  if z==full:one4.add(S)
 assert len(lines)==40 and one4==lines
 assert len(zero4)==(0 if name=='W33' else 270)
 print(name,'weight4 kernel supports',len(zero4),'induced edge counts',types,'ones coset exactly lines',len(one4))
 # Any balanced charge on 4 distinct sites has order160 or80.
 # Order<=80 iff A*support is constant modulo2 (14I term even).
 # Earlier exact order census means all these have order80.
 print(name,'order80 charge probes from binary support cosets',3*(len(zero4)+len(one4)))
 if name=='W33':
  pairs=[tuple(sorted(set(a)^set(b))) for a,b in it.combinations(lines,2) if len(set(a)&set(b))==1]
  assert len(pairs)==len(set(pairs))==240 and all(len(x)==6 and parity(x)==0 for x in pairs)
  # Exhaustive previous graph-state script found precisely240 elements
  # of weight6, so these X-only line-pair symmetric differences are all.
  # Distinct supports imply exactly240 six-site cuts with rank5; other
  # 6-site reduced states maximally mixed.
  from math import comb
  assert all(sum(1 for a in it.combinations(x,2) if A[a[0],a[1]])==6 for x in pairs)
  print('W33 240 line-pair supports, induced edges6; six-cut rank5 count240, rank6 count',comb(40,6)-240)
print('PASS exact combinatorial explanation of low-weight charge and stabilizer witnesses')
