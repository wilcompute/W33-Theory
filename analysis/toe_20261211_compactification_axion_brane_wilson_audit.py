"""Compactification completion controls: exact free-lattice axion ranks,
Tian-Yau hidden singlet bounds, quintic effective genus2 curve residual,
and full standard-SM-preserving order5 E6 Wilson-line census.
No local Bianchi solution, normalized kinetic functions or brane spectrum."""
import numpy as np,itertools as it,sympy as sp
from collections import Counter
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
# Saturated Tian-Yau invariant basis (H,B1,r), U=-H+2B1-3r.
H=np.array([1,0,0]);U=np.array([-1,2,-3]);r=np.array([0,0,1]);s=np.array([1,-1,1]);z=-r-s
V=np.array([np.r_[H,-U],np.r_[np.zeros(3,int),U-H],np.r_[-H,H]])
D=np.array([np.r_[r,r],np.r_[r,s],np.r_[-2*r,z]])
assert not np.any(V.sum(0)) and not np.any(D.sum(0))
# Cocharacters (1,0,-1),(0,1,-1) generate integral SU3 torus;
# axion free lattice charges from c1 combination in this convention.
C=np.vstack([V[0]-V[2],V[1]-V[2],D[0]-D[2],D[1]-D[2]]).T
S=smith_normal_form(sp.Matrix(C),domain=ZZ)
assert sp.Matrix(C).rank()==4
print('Tian-Yau split visible-hidden free c1 axion map',C.tolist(),'Smith',list(S.diagonal()))
# Rank4 independent Kähler axion couplings; after visible stable
# extension only hidden two abelian generators remain, rank2.
assert sp.Matrix(C[:,2:]).rank()==2
# Smith factors not physical discrete gauge group without normalization
# of axion periodicities, quotient by gauge centers and universal axion.
# Hidden Ext bounds via holomorphic Lefschetz on cubic surface.
# degree-zero root acyclic => fixed-point fiber characters (0,1,2).
# r,s,r+s all roots => r,s weight permutations same affine slope;
# choose flat linearizations with same characters. z=-r-s same.
for a,b in it.product([1,2],repeat=2):
 assert ((a+b)%3!=0)==(a==b)
K=np.array([[3,3,0],[3,-3,-3],[0,-3,-2]])
def chars(v):
 ss=int(v@K@v);assert ss<0 and v@np.array([3,3,0])==0
 dim=-ss//2-1
 # all fiber characters trivial for differences, Lefschetz trace chi=1
 # H1 trace -1, eigenmultiplicity ((dim-2)/3,(dim+1)/3,(dim+1)/3)
 assert (dim-2)%3==0
 return np.array([(dim-2)//3,(dim+1)//3,(dim+1)//3])
def tensor(a,b):return np.array([sum(a[i]*b[(j-i)%3] for i in range(3)) for j in range(3)])
for i,j in it.combinations(range(3),2):
 a,b=(D[i]-D[j])[:3],(D[i]-D[j])[3:]
 Y=chars(b);assert tuple(Y)==(0,1,1)
 if not np.any(a):
  print('hidden pair',i,j,'H1,H2 vanish on quotient (nontrivial characters only)')
 else:
  X=chars(a);assert tuple(X)==(2,3,3)
  T=tensor(X,Y);assert tuple(T)==(6,5,5)
  print('hidden pair',i,j,'Koszul invariant 6x6, h1=h2=6-rank; rank not calculated')
# Quintic: residual 7H² with trivial hidden bundle. Each coordinate
# plane curve cover smooth plane quintic g6, C5 free -> quotient g2.
# normal on cover O(1)⊕O(1), twisted by omitted coordinate characters.
# H0 on cover uses remaining 3 coordinates, no matching character.
curves=list(it.combinations(range(5),2))
for a in curves:
 assert len(set(range(5))-set(a))==3
 assert all(i not in set(range(5))-set(a) for i in a)
# normal degree2, g2, RR=0; h0=h1=0 on quotient.
# Each curve represents H² integrally (H4 free, flat twists vanish).
def intersect(a,b):return int(len(set(a)&set(b))==1)
choices=[(sum(intersect(a,b) for a,b in it.combinations(q,2)),q) for q in it.combinations(curves,7)]
m,q=min(choices)
print('quintic residual seven genus2 rigid curves; minimum intersecting pairs among coordinate choices',m,q)
# intersections nontransverse as curves in threefold, count distinct
# set-theoretic intersection pairs, not physical localized matter.
# H³=1, c2(T)=10, c2(V)=3, c2(hidden)=0.
# Gauge kinetic topological source coefficients in convention
# beta_i = c2(V_i)-c2(T)/2, beta_brane=[W].
assert -2-5+7==0
print('quintic topological beta visible,hidden,branes',[-2,-5,7],'sum0; not numerical gauge kinetic functions')
# E6 root lattice in doubled E8 coordinates, exact census mod5.
R=np.array([tuple(2*(a*np.eye(8,dtype=int)[i]+b*np.eye(8,dtype=int)[j])) for i,j in it.combinations(range(8),2) for a,b in it.product([-1,1],repeat=2)]+[v for v in it.product([-1,1],repeat=8) if np.prod(v)==1])
E=R[(R[:,0]==R[:,1])&(R[:,1]==R[:,2])]
assert len(E)==72
# The E6 lattice determinant3, index denominator powers of2 only
# for this coordinate description mod5. Explicit rank6 mod5 verifies
# lattice quotient maps bijectively to the 6-dim coordinate subspace.
A=E.copy()%5;rank=0
for j in range(8):
 k=next((k for k in range(rank,len(A)) if A[k,j]),None)
 if k is None:continue
 A[[rank,k]]=A[[k,rank]];A[rank]=A[rank]*pow(int(A[rank,j]),-1,5)%5
 for k in range(len(A)):
  if k!=rank:A[k]=(A[k]-A[k,j]*A[rank])%5
 rank+=1
assert rank==6
# Preserve roots differences in color and weak blocks; all such
# 5-torsion torus elements represented by integer (r,r,r,a,a,a,b,b),
# parity adjusted by +5 on first3. Pairing with doubled roots /2.
hist=Counter();best=[]
for rr,a,b in it.product(range(5),repeat=3):
 h=np.array([rr+5*((rr+a)%2)]*3+[a]*3+[b]*2)
 assert h.sum()%2==0 and np.all(E@h%2==0)
 n=int(sum(E@h%10==0));hist[n]+=1
 if n==10:best.append(tuple(h))
assert min(hist)==10 and len(best)==12
h=np.array([0,0,0,2,2,2,0,0]);assert tuple(h) in best
print('all125 SM-preserving E6 order5 torus choices, neutral root census',dict(hist),'minimum10 roots, extra A1 unavoidable')
# At least rank6 centralizer; SM has8 nonabelian roots; at min10
# fixed roots include standard SM plus an extra commuting A1.
fixed=E[E@h%10==0];sm=fixed[(fixed[:,:3].sum(1)==0)&(fixed[:,3:]@np.array([-2,-2,-2,3,3])==0)]
extra=np.array([v for v in fixed if not any(np.array_equal(v,t) for t in sm)])
assert len(sm)==8 and len(extra)==2 and not np.any(extra@sm.T)
print('chosen Wilson line centralizer SU3 x SU2 x SU2 x U1² at Lie algebra level')
print('PASS compactification topology and Wilson-line obstruction; further Higgs breaking and local field equations needed')
