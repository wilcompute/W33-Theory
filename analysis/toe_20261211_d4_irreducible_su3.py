#!/usr/bin/env python3
"""Irreducible SU(3) finite D4 Wilson-overlap background.
Charge-two tests at L=3,4,5; all three colors mixed at L=3.
No general interacting index theorem or particle generation claim.
"""
import numpy as np,itertools as it
from scipy.linalg import eigvalsh
B=np.array([[1,0,0,0],[-1,1,0,0],[0,-1,1,1],[0,0,-1,1]])
I=np.eye(4,dtype=int);roots=[I[i]+s*I[j] for i,j in it.combinations(range(4),2) for s in [-1,1]]
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);E=np.eye(2)
g=[np.kron(X,X),np.kron(X,Y),np.kron(X,Z),np.kron(Y,E)];g5=g[0]@g[1]@g[2]@g[3]
def kernel(L,charges,eps=0):
 n=L**4;c=len(charges);dim=n*c;h=np.zeros((4*dim,4*dim),complex);p=np.array(list(it.product(range(L),repeat=4)));links=[]
 for t,r in enumerate(roots):
  a=np.rint(np.linalg.solve(B,r)).astype(int);assert np.array_equal(B@a,r)
  y=p+a;d=np.ravel_multi_index((y%L).T,(L,)*4)
  phase=sum((p[:,i]+a[i]/2)*a[j]-L*(y[:,i]//L)*y[:,j] for i,j in [(0,1),(2,3)])*2*np.pi/L**2
  V=np.eye(c,dtype=complex)
  if c==3:
   i,j=list(it.combinations(range(3),2))[t%3];V[i,i]=V[j,j]=np.cos(eps);V[i,j]=V[j,i]=1j*np.sin(eps)
  U=np.array([V@np.diag(np.exp(1j*f*np.array(charges))) for f in phase]);links.append((d,U))
  u=np.zeros((dim,dim),complex)
  for i,j in enumerate(d):u[c*i:c*i+c,c*j:c*j+c]=U[i]
  h+=np.kron(g5,(2*np.eye(dim)-u-u.conj().T)/12)+np.kron(g5@sum(v*ga for v,ga in zip(r,g)),(u-u.conj().T)/12)
 loops=[]
 for (da,ua),(db,ub) in it.combinations(links,2):
  i=0;j=da[i];k=db[i];assert db[j]==da[k]
  loops.append(ua[i]@ub[j]@ua[k].conj().T@ub[i].conj().T)
 assert np.allclose(h,h.conj().T)
 return h,np.kron(g5,np.eye(dim)),loops
def index(h):
 ev=eigvalsh(h,check_finite=False);assert min(abs(ev))>1e-8
 return -int(np.sign(ev).sum())//2,float(min(abs(ev)))
if __name__=='__main__':
 for L in [3,4,5]:
  h,m,_=kernel(L,[2]);rows=[(mu,index(h-mu*m)) for mu in [.8,1.,1.2,1.4,1.6]]
  assert rows[1][1][0]==-4
  print('q2',L,rows,flush=True)
 h0,m,_=kernel(3,[1,1,-2]);h,m,loops=kernel(3,[1,1,-2],.03)
 i0,g0=index(h0-m);i1,g1=index(h-m)
 ds=np.linalg.svd(np.vstack([np.kron(np.eye(3),u)-np.kron(u.T,np.eye(3)) for u in loops]),compute_uv=False)
 delta=np.linalg.norm(h-h0,2);print('su3',i0,g0,i1,g1,delta,ds,flush=True)
 a,b=index(h0-1.2*m),index(h-1.2*m);print('mu1.2',a,b,flush=True)
 bound=2*(1+np.sqrt(2))*.03
 assert i0==i1==a[0]==b[0]==-6 and sum(ds>1e-8)==8 and delta<bound<a[1]
 print('PASS SU3 irreducible finite gauge background')
