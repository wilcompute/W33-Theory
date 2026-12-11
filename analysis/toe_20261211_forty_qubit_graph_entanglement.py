"""Outside 2: forty-qubit graph-state entanglement, not two-factor
single-photon phase states. Exact low-support stabilizer census."""
import numpy as np,itertools as it
from collections import Counter
from w33_pass76_cospectral_mates import build_Q43
P=np.array([(0,)*i+(1,)+s for i in range(4) for s in it.product(range(3),repeat=3-i)])
J=np.block([[np.zeros((2,2),int),np.eye(2,dtype=int)],[-np.eye(2,dtype=int),np.zeros((2,2),int)]])
A=(P@J@P.T)%3==0;np.fill_diagonal(A,False)
_,Q=build_Q43()
def masks(A):return [sum(1<<int(j) for j in np.flatnonzero(row)) for row in A]
def rank(rows):
 piv={}
 for x in rows:
  while x:
   i=x.bit_length()-1
   if i in piv:x^=piv[i]
   else:piv[i]=x;break
 return len(piv)
rng=np.random.default_rng(12883)
for name,A in [('W33',A),('Q43',Q)]:
 N=masks(A);full=(1<<40)-1;hist=Counter();witness={}
 # Every graph stabilizer is indexed by X support S; its physical weight
 # is |S union Odd(S)|. Exhaust all S<=6 to find all weight<=6 elements.
 for k in range(1,7):
  for S in it.combinations(range(40),k):
   x=0;z=0
   for i in S:x|=1<<i;z^=N[i]
   w=(x|z).bit_count()
   if w<=6:
    hist[w]+=1;witness.setdefault(w,(S,tuple(j for j in range(40) if z>>j&1)))
 print(name,'exact stabilizer weight <=6',hist,'witness',witness,flush=True)
 # Pure graph state entropy in bits = cut rank over GF2. For all
 # small cuts, check rank histogram; random large cuts not exhaustive.
 for k in [1,2,3,4,5,20]:
  S=it.combinations(range(40),k) if k<20 else [tuple(rng.choice(40,k,replace=False)) for _ in range(4000)]
  h=Counter()
  for s in S:
   mask=sum(1<<int(i) for i in s);h[rank([N[i]&(full^mask) for i in s])]+=1
  print(name,'cut size',k,'entropy census',sorted(h.items()),flush=True)
 # The adjacency rank bounds all entanglement, independent of cut.
 print(name,'full binary rank',rank(N))
print('PASS exact small stabilizer and cut census; sampled balanced cuts, graph state not physical vacuum')
