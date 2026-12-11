"""Nonlinear geometric 5-to-1 Regge subdivision of a Euclidean
4-simplex with FCC spatial base, scalar finite-element perfect
massless control. Flat sector only, not full nonlinear GR."""
import numpy as np,itertools as it
from collections import defaultdict
from math import factorial
P=np.array([[0,0,0,0],[0,1,1,0],[1,0,1,0],[1,1,0,0],[0,0,0,1]],float)
tet=[tuple(range(5))]
sub=[tuple(i for i in range(6) if i!=j) for j in range(5)]
def gram(s,L):
 a=s[0];b=s[1:]
 return (L[a,b][:,None]+L[a,b][None,:]-L[np.ix_(b,b)])/2
def bary(s,L):
 G=gram(s,L);assert np.linalg.eigvalsh(G)[0]>0
 V=np.sqrt(np.linalg.det(G))/factorial(len(s)-1)
 A=np.vstack([-np.ones(len(s)-1),np.eye(len(s)-1)])
 return V,A@np.linalg.inv(G)@A.T
def Lmatrix(q):
 L=np.zeros((6,6));L[:5,:5]=np.sum((P[:,None]-P[None,:])**2,axis=-1)
 L[5,:5]=L[:5,5]=q
 return L
def curv(q,S):
 L=Lmatrix(q);angles=defaultdict(float)
 for s in S:
  _,B=bary(s,L)
  for i,j in it.combinations(range(5),2):
   tri=tuple(v for k,v in enumerate(s) if k not in [i,j])
   angles[tri]+=np.arccos(np.clip(-B[i,j]/np.sqrt(B[i,i]*B[j,j]),-1,1))
 keys=sorted(angles);A=np.array([np.sqrt(np.linalg.det(gram(t,L)))/2 for t in keys])
 D=np.array([(2*np.pi if 5 in t else np.pi)-angles[t] for t in keys])
 return A,D,keys
def scalar(q,S,m=0):
 L=Lmatrix(q);K=np.zeros((6,6))
 for s in S:
  V,B=bary(s,L);K[np.ix_(s,s)]+=V*(B+m*m*(np.ones((5,5))+np.eye(5))/30)
 return K
def schur(K):return K[:5,:5]-np.outer(K[:5,5],K[5,:5])/K[5,5]
base=curv(np.ones(5),tet);S0=base[0]@base[1]
K0=scalar(np.ones(5),tet)[:5,:5];Kmass=scalar(np.ones(5),tet,1)[:5,:5]
rng=np.random.default_rng(1211)
for w in [np.ones(5)/5,*rng.dirichlet(np.ones(5)*4,4)]:
 x=w@P;q=np.sum((P-x)**2,axis=1);A,D,keys=curv(q,sub)
 assert abs(A@D-S0)<1e-10
 inside=np.array([5 in t for t in keys]);assert np.max(abs(D[inside]))<1e-10
 # Analytic first derivatives of Gram determinant and dihedral angles.
 L=Lmatrix(q);JA=np.zeros((5,len(keys)));JD=JA.copy()
 for k,v in enumerate(np.eye(5)):
  dL=np.zeros((6,6));dL[5,:5]=dL[:5,5]=v
  for j,t in enumerate(keys):
   JA[k,j]=A[j]*np.trace(np.linalg.solve(gram(t,L),gram(t,dL)))/2
  for s in sub:
   Gi=np.linalg.inv(gram(s,L));R=np.vstack([-np.ones(4),np.eye(4)])
   B=R@Gi@R.T;dB=-R@Gi@gram(s,dL)@Gi@R.T
   for i,j in it.combinations(range(5),2):
    tri=tuple(v for k,v in enumerate(s) if k not in [i,j])
    n=np.sqrt(B[i,i]*B[j,j]);co=-B[i,j]/n
    dc=-dB[i,j]/n-co*(dB[i,i]/B[i,i]+dB[j,j]/B[j,j])/2
    JD[k,keys.index(tri)]+=dc/np.sqrt(1-co*co)
 H=JA@JD.T
 G=2*(x-P)
 assert np.linalg.norm(H-H.T)<1e-6
 assert np.linalg.norm(H@G)<1e-6
 ev=np.linalg.eigvalsh((H+H.T)/2)
 assert np.sum(abs(ev)>1e-6)==1
 # exact piecewise affine massless scalar elimination reproduces
 # unsubdivided simplex for every interior position.
 K=scalar(q,sub);assert np.allclose(schur(K),K0,atol=1e-10)
 assert np.allclose(-K[5,:5]/K[5,5],w)
 Km=scalar(q,sub,1);dm=np.linalg.norm(schur(Km)-Kmass)
 assert dm>1e-7
 print('interior barycentric',w.tolist(),'Regge action',A@D,'Hessian spectrum',ev.tolist(),'massive scalar subdivision residual',dm)
# Four flat vertex translations, one nonflat squared-edge perturbation.
# Finite nonlinear displacement symmetry only on flat geometric locus;
# Hessian null directions verified at five placements, not generic curvature.
print('PASS flat Regge 5-to-1 geometric symmetry and massless scalar coarse-graining; massive scalar breaks naive invariance, full Lorentzian HDA unresolved')
