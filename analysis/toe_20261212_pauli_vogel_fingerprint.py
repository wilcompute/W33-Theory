"""Native W33 Pauli Lie bracket and exact Vogel character fingerprint."""
from itertools import product
from fractions import Fraction as F
import numpy as np
import sympy as sp
import json
from collections import defaultdict
def run():
 V=[v for v in product(range(3),repeat=4) if any(v)];ix={v:i for i,v in enumerate(V)};D=len(V);assert D==80
 neg=[ix[tuple(-a%3 for a in v)] for v in V]
 def bracket(i,j):
  a,b=V[i],V[j];s=(a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])%3
  return (ix[tuple((x+y)%3 for x,y in zip(a,b))],1 if s==1 else -1) if s else None
 ad=[[bracket(i,j) for j in range(D)] for i in range(D)]
 jac=0
 for i,j,k in product(range(D),repeat=3):
  row=defaultdict(int)
  for a,b,c in [(i,j,k),(j,k,i),(k,i,j)]:
   q=ad[b][c]
   if q is None:continue
   z=ad[a][q[0]]
   if z is not None:row[z[0]]+=q[1]*z[1]
  assert not any(row.values());jac+=1
 # normalized Killing metric is -54 on opposite displacement labels.
 tr=[]
 for i in range(D):
  j=neg[i];v=0
  for k,q in enumerate(ad[j]):
   if q is not None:
    z=ad[i][q[0]]
    if z is not None and z[0]==k:v+=q[1]*z[1]
  tr.append(v)
 assert len(set(tr))==1 and abs(tr[0])==54
 scale=tr[0]
 blocks=defaultdict(list)
 for i,j in product(range(D),repeat=2):blocks[tuple((a+b)%3 for a,b in zip(V[i],V[j]))].append((i,j))
 M=[0]*9;S=[0]*9
 es=[F(-1),F(-1,2),F(-1,9),F(0),F(1,9)]
 # beta=2, gamma=9; -gamma/2t=-1/2 merged.
 for ls in blocks.values():
  loc={v:i for i,v in enumerate(ls)};n=len(ls);A=np.zeros((n,n),np.int64);I=np.eye(n,dtype=np.int64)
  for k,(i,j) in enumerate(ls):
   for a,b in enumerate(neg):
    u,v=ad[a][i],ad[b][j]
    if u is not None and v is not None:A[loc[u[0],v[0]],k]+=u[1]*v[1]
  P=I.copy()
  for e in es:P=P@(A-int(scale*e)*I)
  assert not P.any()
  P=I;sw=[loc[j,i] for i,j in ls]
  for k in range(9):
   M[k]+=sum(map(int,P.diagonal()));S[k]+=sum(int(P[sw[i],i]) for i in range(n))
   if k<8:P=P@A
 moments=[F(v,scale**k) for k,v in enumerate(M)];sw=[F(v,scale**k) for k,v in enumerate(S)]
 assert moments[1:4]==[0,80,-20]
 X=sp.Matrix([[e**k for e in es] for k in range(5)]).inv()
 m=X*sp.Matrix(moments[:5]);s=X*sp.Matrix(sw[:5]);channels=[[str(e),int((a+b)/2),int((a-b)/2)] for e,a,b in zip(es,m,s)]
 assert sum(a+b for _,a,b in channels)==6400
 # Recover Vogel projective parameters without labels from two diagram ratios.
 def fingerprint(d,m4,m6):
  w=F(2,3)*(4-8*m4/d);assert w
  sig=F(2,3)*(32*m6/d-12+F(17,2)*w)/w
  z=sp.symbols('z');poly=z**3-z**2+(sig-2)*z-(w-sig)
  roots=sp.solve(poly,z)
  assert all(x.is_Rational for x in roots)
  return list(map(str,sorted(roots)))
 p=fingerprint(D,moments[4],moments[6]);assert p==['-2/9','2/9','1']
 e8=fingerprint(248,F(341,15),F(69161,13500));assert e8==['-1/15','2/5','2/3']
 return dict(native_dim=D,Jacobi_triples=jac,Killing_pairing=scale,blocks=len(blocks),channels=channels,ladder_moments=list(map(str,moments)),
  native_Vogel_projective=p,E8_Vogel_projective=e8,
  scope='native two-qutrit Pauli commutator realizes sl9 after complex scalar rescaling; exact distinct Vogel fingerprint, no identification with exceptional E8')
if __name__=='__main__':print(json.dumps(run(),indent=2))
