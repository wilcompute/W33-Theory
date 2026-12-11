"""Exact invariant up Yukawa of Braun reference and restricted
Higgs-preserving deformation scan. Modular candidates checked over Q.
No claim of stability of arbitrary perturbed maps."""
import numpy as np,itertools as it,sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy import QQ
from toe_20261211_braun_c25_monad_character_yukawa_audit import F,fc,columns,orbitbasis,rank,null,direction,mon,deg,add,p
def lift(M):return (M+p//2)%p-p//2
def exact(A,M):
 A=sp.Matrix(lift(A).tolist());M=sp.Matrix(lift(M).tolist())
 L=DomainMatrix.from_Matrix(A.T).convert_to(QQ).nullspace().to_Matrix()
 assert L.rows==1
 Q=[];R=M
 for j in range(7):
  v=sp.eye(7)[:,j]
  if R.row_join(v).rank()>R.rank():R=R.row_join(v);Q.append(j)
 C=orbitbasis('C',0,0);B=orbitbasis('CC',0,0);ix={v[0][0]:j for j,v in enumerate(B)}
 Y=sp.zeros(3)
 for i,j in it.product(range(3),repeat=2):
  v=sp.zeros(len(B),1)
  for (a,t),c in C[Q[i]]:
   for (b,u),d in C[Q[j]]:
    k=ix.get((add(a,b),tuple(sorted(t+u))))
    if k is not None:v[k]+=c*d
  Y[i,j]=(L*v)[0]
 g=next(x for x in Y if x)
 Y/=g
 print('exact invariant cubic',Y.tolist(),'rank',Y.rank())
 return Y.rank()
A=fc(0,0,F);M=columns('B','C',0,0,F);assert exact(A,M)==2
# 20 invariant orbit directions, one per source block/target/monomial
D=[]
for i in [0,5]:
 for j in range(5):
  for a in mon(3-deg[i]):
   if (j-i%5+sum(k*x for k,x in enumerate(a)))%5:continue
   d=direction(i,j,a);A1=np.c_[columns('BC','CC',0,0,d),np.zeros((len(A),len(A.T)-len(orbitbasis('BC',0,0))),int)]
   M1=columns('B','C',0,0,d)
   D.append(((i,j,a),A1,M1))
assert len(D)==20
C=orbitbasis('C',0,0);B=orbitbasis('CC',0,0);ix={v[0][0]:j for j,v in enumerate(B)}
def yuk(A,M):
 L=null(A.T);assert L.shape[1]==1
 Q=[];R=M
 for j in range(7):
  v=np.eye(7,dtype=int)[:,j]
  if rank(np.c_[R,v])>rank(R):R=np.c_[R,v];Q.append(j)
 if len(Q)!=3:return -1
 Y=np.zeros((3,3),int)
 for i,j in it.product(range(3),repeat=2):
  v=np.zeros(len(B),int)
  for (a,t),c in C[Q[i]]:
   for (b,u),d in C[Q[j]]:
    k=ix.get((add(a,b),tuple(sorted(t+u))))
    if k is not None:v[k]+=c*d
  Y[i,j]=(L.T@v%p)[0]
 return rank(Y)
# Tangent to Higgs locus: L D ker A =0. Search integer +/-1 and +/-2
# along single directions and tangent two-direction combinations.
L=null(A.T);N=null(A)
v=[(L.T@a@N%p).ravel() for _,a,m in D]
print('Higgs locus first-order constraint rank',rank(np.array(v).T),'of20')
cnt={};candidates=[]
def test(key,a,m):
 a%=p;m%=p
 if rank(m)!=4:return
 q=len(a)-rank(a);cnt[q]=cnt.get(q,0)+1
 if q==1:
  k=yuk(a,m)
  if k==3:
   candidates.append(key);print('mod101 full-rank Higgs-preserving candidate',key)
   exact(a,m)
for i,(key,a,m) in enumerate(D):
 for t in [-2,-1,1,2]:test((key,t),A+t*a,M+t*m)
for i,j in it.combinations(range(20),2):
 for t in [-1,1]:
  if np.any((v[i]+t*v[j])%p):continue
  test((D[i][0],D[j][0],t),A+D[i][1]+t*D[j][1],M+D[i][2]+t*D[j][2])
print('bounded scan invariant Higgs-cokernel dimension census',cnt,'full rank candidates',len(candidates))
print('PASS exact reference cubic rank and bounded deformation audit; no exhaustive Higgs-locus classification')
