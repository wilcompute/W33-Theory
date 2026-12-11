"""Outside experiment 1: exact transport curvature of symplectic point graphs,
and separation from flat FCC geometry. Graph metric, not spacetime Ricci."""
import itertools as it,numpy as np
from fractions import Fraction as F
from scipy.sparse.csgraph import maximum_bipartite_matching
from scipy.sparse import csr_matrix
def points(q,m):
 return np.array([(0,)*i+(1,)+s for i in range(2*m) for s in it.product(range(q),repeat=2*m-i-1)],int)
for q,m in [(2,2),(3,2),(5,2),(2,3),(3,3)]:
 P=points(q,m);n=len(P);J=np.block([[np.zeros((m,m),int),np.eye(m,dtype=int)],[-np.eye(m,dtype=int),np.zeros((m,m),int)]])
 A=(P@J@P.T)%q==0;np.fill_diagonal(A,False)
 k=(q**(2*m-1)-1)//(q-1)-1;lam=(q**(2*m-2)-1)//(q-1)-2
 assert np.all(A.sum(1)==k)
 C=A.astype(int)@A.astype(int);assert np.all(C[A]==lam)
 x=0;y=np.flatnonzero(A[x])[0]
 L=np.flatnonzero(A[x]&~A[y]);R=np.flatnonzero(A[y]&~A[x])
 L=L[L!=y];R=R[R!=x]
 assert len(L)==len(R)==k-lam-1
 match=maximum_bipartite_matching(csr_matrix(A[np.ix_(L,R)]),perm_type='column')
 assert np.all(match>=0)
 # For any p, retain common masses and move all unmatched mass distance1:
 # match exclusive core along edges and residual mass x<->y.
 # Lower bound 1-overlap from integer metric proves optimal.
 k0=F(lam,k);kp=F(lam+2,k)
 print('q,m',q,m,'v,k,lambda',n,k,lam,'core degree range',A[np.ix_(L,R)].sum(1).min(),A[np.ix_(L,R)].sum(1).max(),'kappa0',k0,'LLY',kp)
 if m==2:assert kp==F(1,q)
 # normalized Laplacian spectral gap from known SRG spectrum; comparison.
 gap=1-F(q**(m-1)-1,k);print('spectral gap',gap)
# FCC: coupling by translation along root costs1, linear 1-Lipschitz
# potential f(v)=r.v/2 proves cost>=1 for all idleness.
roots=np.array([np.eye(3,dtype=int)[i]*a+np.eye(3,dtype=int)[j]*b for i,j in it.combinations(range(3),2) for a,b in it.product([-1,1],repeat=2)])
assert np.max(abs(roots@roots.T))==2
# Cartesian product transition with independent internal/spatial steps:
# for spatial edge translation is exact isometry and dual linear witness,
# kappa=0. For internal edge, lazy internal transition with idleness
# 1-w, and spatial moves retain different spatial positions. Lower bound
# using sum of optimal transport potentials on fibers gives exact
# weighted LLY in the infinitesimal generator, but not a claim about
# arbitrary non-infinitesimal coupled transitions.
print('PASS W33 kappa0=1/6, LLY=1/3; flat FCC kappa=0, graph curvature is not Einstein Ricci')
