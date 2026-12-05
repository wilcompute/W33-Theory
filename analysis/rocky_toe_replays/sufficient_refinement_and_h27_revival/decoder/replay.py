"""Exact symmetry and Pauli-fault census for the fixed-check H27 extraction."""
from itertools import product
from collections import Counter
import json
F=range(3); basis=list(product(F,repeat=4))
def dot(a,b):return sum(x*y for x,y in zip(a,b))%3
def A(v):
 a,b,c,o=v
 return a,b,c,(o+b-a)%3
def B(v):
 a,b,c,o=v
 return (a-o)%3,(b+o)%3,c,o
def Ai(v):
 a,b,c,o=v
 return a,b,c,(o-b+a)%3
def Bi(v):
 a,b,c,o=v
 return (a+o)%3,(b-o)%3,c,o
gates=[(A,Ai),(B,Bi),(A,Ai)]
for g,gi in gates:
 for v in basis:
  assert gi(g(v))==v
  assert (g(v)[0]+g(v)[1])%3==(v[0]+v[1])%3
  assert g(((v[0]+1)%3,(v[1]+1)%3,v[2],v[3]))==tuple((g(v)[i]+(i<2))%3 for i in range(4))
for s,x,o in product(F,repeat=3):
 v=(x,(x+s)%3,(x+2*s)%3,o)
 w=A(B(A(v)))
 assert w[0]==w[1]==w[2] or o!=0
 assert (w[1]-w[0])%3==(-o)%3 and w[3]==s
 assert (w[0]+w[1])%3==(v[0]+v[1])%3
 assert sum(w[:3])%3==sum(v[:3])%3==0
def conj(E,g,gi):
 u,v=E
 e=[tuple(int(i==j) for i in range(4)) for j in range(4)]
 return g(u),tuple(dot(v,gi(w)) for w in e)
params=[(a,b,0,o) for a,b,o in product(F,repeat=3)]
hist=[]
for t in range(3):
 C=Counter()
 for u,v in product(params,repeat=2):
  if not any(u+v):continue
  E=(u,v)
  for g,gi in gates[t+1:]:E=conj(E,g,gi)
  a,b=E
  syndrome=(sum(a[:3])%3,sum(b[:3])%3)
  reset=(a[1]-a[0])%3
  U=(a[3],b[3])
  C['all']+=1
  C['harmful']+=U!=(0,0)
  if syndrome!=(0,0):C['caught_original_checks']+=1
  elif U!=(0,0):C['silent_harm_original']+=1
  if syndrome!=(0,0) or reset:C['caught_with_reset']+=1
  elif U!=(0,0):C['silent_harm_with_reset']+=1
 hist.append(dict(C))
# Source reset after true erasure: stationary spare triple |x,x,x>.
# The survivor pair |y,y> goes to the old spare sites; third spare is replacement.
refresh_cases=0
for s,y,x in product(F,repeat=3):
 # unique old coordinates with logical=s and erased coordinate=y
 a=(y+s)%3;b=(y+2*s)%3
 a,b,_,o=A(B(A((a,b,0,0))))
 assert (a,b,o)==(y,y,s)
 # two physical SWAPs (old active positions 0,1 with spare positions 2,3)
 w=[a,b,x,x,x,o]
 w[0],w[2]=w[2],w[0]
 w[1],w[3]=w[3],w[1]
 assert w==[x,x,y,y,x,s]
 refresh_cases+=1
print(json.dumps(dict(per_gate_pauli_faults=hist,source_refresh_basis_paths=refresh_cases),indent=2))
