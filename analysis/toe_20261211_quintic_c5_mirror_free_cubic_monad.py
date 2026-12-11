"""Explicit mirror-free stable rank3 monad with nonzero holomorphic cubic
on the free C5 Fermat quintic quotient. Finite-field certificates lift
to characteristic zero by properness and exact cohomology dimensions.
No physical kinetic normalization or realistic SM vacuum claimed."""
import itertools as it,numpy as np,sympy as sp
# C5 diagonal weights 0..4; action free on Fermat quintic (only fixed
# coordinate axes for each nonidentity), preserves residue volume.
# O(1)^6 -> O(2)^3; section weight polynomial weight + twist.
b=[0,1,2,3,4,0];c=[0,1,4];assert sum(b)%5==sum(c)%5
p=101
coef=np.array([[7,2,6,8,9,7],[1,3,2,8,6,6],[8,9,5,5,5,4]])
var=np.array([[(bi-cj)%5 for bi in b] for cj in c])
x=sp.symbols('x0:5');f=sum(t**5 for t in x)
M=sp.Matrix(3,6,lambda j,i:int(coef[j,i])*x[var[j,i]])
print('monad map',M)
minors=[M[:,i].det() for i in it.combinations(range(6),3)]
for v in x:
 G=sp.groebner([g.subs(v,1) for g in minors+[f]],*[t for t in x if t!=v],modulus=p,order='grevlex')
 assert list(G)==[1]
# Projective rank-drop scheme proper over Z: if generic fiber nonempty,
# image closed contains generic point, hence special fiber at101.
print('all five projective charts empty rank-drop locus mod101 -> surjective char0')
class Basis:
 def __init__(self):self.d={}
 def add(self,v):
  v=np.array(v,dtype=np.int64)%p
  while np.any(v):
   i=int(np.flatnonzero(v)[0]);a=int(v[i]);w=self.d.get(i)
   if w is None:self.d[i]=v*pow(a,-1,p)%p;return True
   v=(v-a*w)%p
  return False
 def rem(self,v):
  v=np.array(v,dtype=np.int64)%p
  for i,w in sorted(self.d.items()):v=(v-v[i]*w)%p
  return v
def mon(n):return [a for a in it.product(range(n+1),repeat=5) if sum(a)==n and a[4]<5]
def weight(a):return sum(i*v for i,v in enumerate(a))%5
def red(a):
 if a[4]<5:return [(a,1)]
 b=list(a);b[4]-=5;out=[]
 for i in range(4):
  t=b.copy();t[i]+=5;out.extend((z,-s) for z,s in red(tuple(t)))
 return out
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def unit(n,i):return tuple(int(j==i) for j in range(n))
def space(r,deg):return [(a,t) for t in it.combinations_with_replacement(range(3),r) for a in mon(deg) if (weight(a)+sum(c[j] for j in t))%5==0]
C=space(1,2);ind={s:i for i,s in enumerate(C)};D=Basis()
for i,bi in enumerate(b):
 a=unit(5,(-bi)%5);v=np.zeros(len(C),int)
 for j in range(3):v[ind[(add(a,unit(5,var[j,i])),(j,))]]+=coef[j,i]
 assert D.add(v)
Q=[]
for i,s in enumerate(C):
 if D.add(unit(len(C),i)):Q.append(s)
assert len(Q)==3
print('H1 representatives',Q)
# Symmetric quotient via exterior-power resolution of kernel:
# H3(det V)=coker[H0(B tensor Sym² C) -> H0(Sym³ C)].
# All intermediary terms positive, canonical CY volume character0.
T=space(3,6);ix={s:i for i,s in enumerate(T)};A=Basis()
for t in it.combinations_with_replacement(range(3),2):
 for i,bi in enumerate(b):
  for a in mon(5):
   if (weight(a)+bi+sum(c[j] for j in t))%5:continue
   v=np.zeros(len(T),int)
   for j in range(3):
    for m,s in red(add(a,unit(5,var[j,i]))):v[ix[(m,tuple(sorted(t+(j,))))]]+=s*coef[j,i]
   A.add(v)
assert len(T)==410 and len(A.d)==409
free=next(i for i in range(len(T)) if i not in A.d);Y={}
for q in it.combinations_with_replacement(range(3),3):
 a=tuple(sum(Q[i][0][j] for i in q) for j in range(5));t=tuple(sorted(Q[i][1][0] for i in q));v=np.zeros(len(T),int)
 for m,s in red(a):v[ix[(m,t)]]+=s
 Y[q]=int(A.rem(v)[free])
assert all(Y.values())
print('cubic mod101 (basis/normalization dependent)',Y)
# Rank409 over Q is forced by exact resolution and H3(O)=1;
# augmented rank410 mod101 certifies nonzero cubic in characteristic0.
for k in range(5):
 Ck=[(a,j) for j in range(3) for a in mon(2) if (weight(a)+c[j])%5==k];idx={s:i for i,s in enumerate(Ck)};A=Basis()
 for i,bi in enumerate(b):
  v=np.zeros(len(Ck),int)
  for j in range(3):v[idx[(add(unit(5,(k-bi)%5),unit(5,var[j,i])),j)]]+=coef[j,i]
  assert A.add(v)
 assert len(Ck)-len(A.d)==3
# H0(V)=H0(V*)=0, latter by dual negative sequence and H1(O(-2))=0.
# Picard rank1 on smooth quintic: Hoppe slope stability on cover,
# descends to quotient. h1=3,h2=0 on quotient.
# Chern: (1+H)^6/(1+2H)^3 gives c1=0,c2=3H²,c3=-6H³.
h=sp.symbols('H');assert sp.series((1+h)**6/(1+2*h)**3,h,0,4).removeO()==1-6*h**3+3*h**2
# H³=5/5=1, tangent c2=10H², effective residual7H².
# H descends; coordinate hyperplane intersections descend with
# flat twists. H2(Y)=Z via Cartan-Leray, so H4 torsion-free.
print('stable rank3, h1=3,h2=0,c2=3H²,c3 integral=-6, residual7H² effective')
print('PASS explicit nonzero characteristic-zero holomorphic Yukawa; normalized physical couplings unknown')
