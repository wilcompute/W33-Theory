from itertools import product
from collections import Counter
from fractions import Fraction as F
import json
from math import comb
L=6; N=L**3; cap=2
idx=lambda v,a: (*[x%L for x in v],a)
shift=lambda v,i: tuple(x+(k==i) for k,x in enumerate(v))
S=[]
for v in product(range(L),repeat=3):
 for a in range(3):
  i,j=(a+1)%3,(a+2)%3
  B={idx(v,i):1,idx(shift(v,i),j):1,idx(shift(v,j),i):-1,idx(v,j):-1}
  S.extend([B,{k:-x for k,x in B.items()}])
def add(A,B):
 R=A.copy()
 for k,x in B.items():R[k]=R.get(k,0)+x
 return tuple(sorted((k,x) for k,x in R.items() if x))
P=S[0]; den={}
for R in S:
 z=add(P,R); E=sum(x*x for _,x in z); assert E!=4 and all(abs(x)<=cap for _,x in z)
 assert 24%(4-E)==0
 den[z]=24//(4-E)
assert len(den)==len(S)
row=Counter()
for i,Q in enumerate(S):
 t=sum(den.get(add(Q,R),0) for R in S)+(6*len(S) if i==0 else 0)
 c=sum(x*Q.get(k,0) for k,x in P.items())
 assert t==(-32 if i==0 else 6 if i==1 else {0:0,1:2,-1:-6}[c])
 row[t]+=1
def magnet(f):
 z={(x,y,z,2):f(x,y) for x,y,z in product(range(L),repeat=3)}
 b=sum((f(x,y)!=f((x+1)%L,y))+(f(x,y)!=f(x,(y+1)%L)) for x,y in product(range(L),repeat=2))
 t=0
 for Q in S:
  assert all(abs(z.get(k,0)+x)<=cap for k,x in Q.items())
  e=sum((z.get(k,0)+x)**2-z.get(k,0)**2 for k,x in Q.items()); assert e in (2,4,6)
  t-=F(1,e)
 assert t==-F(3*N,2)-F(L*b,6)
 return b,int(t)
def ribbon(l):
    full=(1<<l)-1
    W=[F(1)]+[F(0)]*full
    for m in range(1,full+1):
        x=sum(W[m^(1<<i)] for i in range(l) if m>>i&1)
        b=sum(((m>>i)^(m>>((i+1)%l)))&1 for i in range(l))
        W[m]=x if m==full else x/b
    assert W[full]==F(comb(2*l-2,l-1),2**(l-1))
    return str(W[full])
print(json.dumps(dict(ribbon_coefficients={l:ribbon(l) for l in range(3,13)},neutral_shell=len(S),row_scaled24=dict(row),even_min='-37/12',odd_min='-35/12',
  checker=magnet(lambda x,y:(x+y)%2),stripe=magnet(lambda x,y:int(x<L//2))),indent=2))
