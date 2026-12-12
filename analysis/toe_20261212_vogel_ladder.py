"""Direct Chevalley Jacobi, adjoint ladder contractions and Vogel exceptional-line positivity.
Exact integer block split Casimir; no input representation dimensions."""
from fractions import Fraction as F
from itertools import product
from collections import deque,defaultdict,Counter
import json
import numpy as np
import sympy as sp

def root_system(n,typ):
 edges=[(i,i+1) for i in range(n-1)] if typ=='A' else [(i,i+1) for i in range(n-2)]+[(2 if typ=='E' else n-3,n-1)]
 G=2*np.eye(n,dtype=np.int64)
 for i,j in edges:G[i,j]=G[j,i]=-1
 L=np.tril(G,-1)+np.eye(n,dtype=np.int64)
 S=set(tuple(v) for v in np.eye(n,dtype=int));q=deque(S)
 while q:
  v=np.array(q.popleft());w=G@v
  for i in range(n):
   z=v.copy();z[i]-=w[i];t=tuple(z)
   if t not in S:S.add(t);q.append(t)
 R=np.array(sorted(S));return G,L,R

def direct(n,typ):
 G,L,R=root_system(n,typ);nr=len(R);d=n+nr;t=nr//n
 W=[(0,)*n]*n+list(map(tuple,R));ix={tuple(v):i+n for i,v in enumerate(R)}
 def bracket(i,j):
  if i<n and j<n:return []
  if i<n:return [(j,int(G[i]@R[j-n]))] if G[i]@R[j-n] else []
  if j<n:return [(k,-a) for k,a in bracket(j,i)]
  a,b=R[i-n],R[j-n];c=tuple(a+b)
  if not any(c):return [(k,-int(z)) for k,z in enumerate(a) if z]
  if c in ix:return [(ix[c],(-1)**int(a@L@b%2))]
  return []
 ad=[[bracket(i,j) for j in range(d)] for i in range(d)]
 # Exhaustive Jacobi on all triples of distinct basis elements via nonzero pairs.
 # Nested term [a,[b,c]] only, accumulate sorted triple cyclic signs.
 jac=defaultdict(int);checks=0
 for b in range(d):
  for c in range(b+1,d):
   for k,v in ad[b][c]:
    for a in range(d):
     if a in (b,c):continue
     p=tuple(sorted((a,b,c)));sg=(-1)**(int(a>b)+int(a>c))
     for z,u in ad[a][k]:
      jac[p+(z,)]+=sg*u*v;checks+=1
 assert not any(jac.values())
 # trace(ad_i ad_j) = 2t metric, checked on Cartan and every opposite pair
 for i in range(d):
  for j in (range(n) if i<n else [ix[tuple(-R[i-n])]]):
   tr=sum(u*v for a in range(d) for b,u in ad[j][a] for k,v in ad[i][b] if k==a)
   target=2*t*(int(G[i,j]) if i<n else -1)
   assert tr==target,(i,j,tr,target)
 Gi=sp.Matrix(G).inv();den=sp.ilcm(*(v.q for v in Gi));den=int(den)
 dual=[(i,j,int(den*Gi[i,j])) for i in range(n) for j in range(n) if Gi[i,j]]
 dual += [(i,ix[tuple(-R[i-n])],-den) for i in range(n,d)]
 # group by total weight; no full d^2 square matrix
 blocks=defaultdict(list)
 for a,b in product(range(d),repeat=2):blocks[tuple(x+y for x,y in zip(W[a],W[b]))].append((a,b))
 params=(-2,2,n+1) if typ=='A' else (-2,4,2*n-4) if typ=='D' else {6:(-2,6,8),7:(-2,8,12),8:(-2,12,20)}[n]
 roots=sorted(set([-2*t*den,-t*den,0]+[-a*den for a in params]))
 # possible roots incl. absent virtual eigenspaces; prove polynomial blockwise
 traces=[0]*9;swaptr=[0]*9;poly_count=0;max_dim=0
 for ww,ls in blocks.items():
  m=len(ls);max_dim=max(max_dim,m);loc={v:i for i,v in enumerate(ls)};O=np.zeros((m,m),np.int64)
  for i,(a,b) in enumerate(ls):
   for u,v,c in dual:
    for x,p in ad[u][a]:
     for y,q in ad[v][b]:O[loc[x,y],i]+=c*p*q
  # exact integer products bound each step before using int64, else object ints
  def mm(A,B):
   if int(np.max(abs(A)))*int(np.max(abs(B)))*m<2**62:return A@B
   return A.astype(object)@B.astype(object)
  I=np.eye(m,dtype=np.int64);P=I
  for z in roots:P=mm(P,O-z*I)
  assert not np.any(P);poly_count+=1
  sw=[loc[b,a] for a,b in ls];P=I
  for k in range(9):
   traces[k]+=sum(map(int,P.diagonal()));swaptr[k]+=sum(int(P[sw[i],i]) for i in range(m))
   if k<8:P=mm(P,O)
 scale=2*t*den
 moments=[F(v,scale**k) for k,v in enumerate(traces)];swmom=[F(v,scale**k) for k,v in enumerate(swaptr)]
 eig=[F(v,scale) for v in roots];V=sp.Matrix([[x**k for x in eig] for k in range(len(eig))])
 mult=V.inv()*sp.Matrix(moments[:len(eig)]);sm=V.inv()*sp.Matrix(swmom[:len(eig)])
 assert all(x.q==1 and x>=0 for x in mult)
 assert all((a+b)%2==0 and abs(b)<=a for a,b in zip(mult,sm))
 assert moments[0]==d*d and moments[1]==0 and moments[2]==d and moments[3]==-F(d,4)
 # Close Vogel's x_n ladder with one trivalent vertex (theta normalization).
 # With our bracket/metric orientation x_n=(-1)^(n+1) (2t)^n M_(n+1)/d.
 aa,bb,cc=params;s=aa*bb+aa*cc+bb*cc;p=aa*bb*cc
 rec=[F(0),F(2*t),F(t*t)]
 for j in range(5):
  rec.append(t*rec[j+2]-s*rec[j+1]+p*rec[j]+F(s*t**(j+1),2)-F(p*t**j,2)-p*(2*t)**j)
 vals=[(-1)**(j+1)*F((2*t)**j,d)*moments[j+1] for j in range(1,8)]
 assert vals==rec[1:],(typ,n,vals,rec)
 return dict(Vogel_x1_to_x7=list(map(str,vals)),type=typ+str(n),dimension=d,coxeter=t,Vogel=params,jacobi_nonzero_nested_terms=checks,weight_blocks=len(blocks),max_block=max_dim,
  normalized_moments=list(map(str,moments)),swap_moments=list(map(str,swmom)),
  eigen_channels=[dict(eigenvalue=str(x),symmetric=int((a+b)/2),antisymmetric=int((a-b)/2)) for x,a,b in zip(eig,mult,sm) if a])
def positivity():
 # d=(a-2t)(b-2t)(c-2t)/(abc), exceptional line a=-2,b=2+t/3,c=2t/3.
 # trace constraints for symmetric split channels with eigenvalues 1/t,-1/6-1/t.
 rows=[]
 for D in [1,3,8,14,28,47,52,78,96,119,133,190,248,287,336,484,603,782,1081,1680,3479]:
  for n in sp.solve(2*(3*sp.Symbol('m')+7)*(5*sp.Symbol('m')+8)-D*(sp.Symbol('m')+4),sp.Symbol('m')):
   if not n.is_Rational:continue
   t=F(3*n+6);a=F(1,t);b=-F(1,6)-a
   if a==b:continue
   M=F(D*(D+1),2)-1;A=(F(D,2)+1-b*M)/(a-b);B=M-A
   # antisymmetric channels have dims d,d(d-3)/2. d=1 is not simple.
   m=[F(1),A,B,F(D),F(D*(D-3),2)]
   es=[-1,a,b,F(-1,2),0]
   ok=all(z>=0 and z.denominator==1 for z in m)
   moments=[sum(x*y**k for x,y in zip(m,es)) for k in range(1,5)]
   assert moments[:3]==[0,D,-F(D,4)],(D,n,moments)
   # principal adjoint character at alpha=-2, rational scaled exponents.
   vs=[F(-2),F(2)+t/3,2*t/3];scale=int(sp.ilcm(*(v.denominator for v in vs),t.denominator))
   vv=[int(v*scale) for v in vs];tt=int(t*scale);z=sp.symbols('z')
   # sinh factors up to monomial shift
   def fac(k):return z**abs(k)-1
   nums=[v-2*tt for v in vv]
   f=sp.Poly(sp.prod(fac(v) for v in nums),z);g=sp.Poly(sp.prod(fac(v) for v in vv),z)
   q,r=sp.div(f,g);reg=r.is_zero
   signed=(1 if sum(v<0 for v in nums+vv)%2==0 else -1)
   pos=reg and all(signed*x>=0 and x.q==1 for x in q.all_coeffs())
   rows.append(dict(dimension=D,m=str(n),t=str(t),split_multiplicities=list(map(str,m)),positive_integral_channels=ok,
    regular_quantum_character=reg,nonnegative_integral_character=pos))
 return rows
def run():
 rows=[direct(n,f) for f,n in [('A',2),('A',3),('D',4),('E',6),('E',7),('E',8)]]
 return dict(direct=rows,exceptional_arithmetic=positivity(),scope='actual Chevalley Jacobi and two-loop ladder weight contractions, rational necessary positivity tests; no construction of universal Lambda algebra or classification of all Jacobi diagrams')
if __name__=='__main__':print(json.dumps(run(),indent=2))
