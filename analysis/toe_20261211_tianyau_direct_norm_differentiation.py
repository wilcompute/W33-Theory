"""Independent finite difference of integrated residue norm on Tian-Yau.
Common projective cuts, batch cubic roots; finite-sample controls.
Not precision physical normalization."""
import numpy as np
from scipy.linalg import null_space
from toe_20261211_tianyau_cayley_residue import B,C
rng=np.random.default_rng(12883)
M0=np.array([[1,0,0,0],[0,2,0,0],[0,0,0,3],[0,0,4,0]],complex)
# Fixed cuts shared for all deformations. Haar complex lines/planes.
N=3000
def haar(m):
 return np.linalg.qr(rng.normal(size=(N,4,m))+1j*rng.normal(size=(N,4,m)))[0]
LX=haar(2);PY=haar(3)
def cubic(L,c,t):
 # diagonal cubic with coefficient c at x0 and t*x1*x2*x3
 a,b=L[...,0],L[...,1];w=np.ones(4,complex);w[0]=c
 co=np.stack([np.sum(w*a**3,axis=-1),3*np.sum(w*a*a*b,axis=-1),3*np.sum(w*a*b*b,axis=-1),np.sum(w*b**3,axis=-1)],axis=-1)
 if t:
  for i in range(4):
   for j in range(4):
    for k in range(4):
     if (i,j,k)!=(1,2,3):continue
     for u in range(8):
      bits=[u>>v&1 for v in range(3)]
      co[...,sum(bits)]+=t*L[...,i,bits[0]]*L[...,j,bits[1]]*L[...,k,bits[2]]
 A=np.zeros(co.shape[:-1]+(3,3),complex);A[...,1,0]=A[...,2,1]=1;A[...,:,-1]=-co[...,:3]/co[...,3,None]
 roots=np.linalg.eigvals(A)
 v=a[...,None,:]+roots[...,None]*b[...,None,:]
 return v/np.linalg.norm(v,axis=-1,keepdims=True)
def sample(t,mode):
 c=1;tx=0;ty=0;M=M0.copy()
 if mode=='trivial':c=np.exp(3*t);M[0,0]=np.exp(t)
 if mode=='diag':c=1+t
 if mode=='xyz':tx=t
 if mode=='yxyz':ty=t
 x=cubic(LX,c,tx);x=x.reshape(-1,4)
 py=np.repeat(PY,3,axis=0);row=np.einsum('ni,ij,njk->nk',x,M,py)
 _,_,vh=np.linalg.svd(row[:,None,:],full_matrices=True);ly=py@vh[:,1:,:].conj().transpose(0,2,1)
 y=cubic(ly,1,ty).reshape(-1,4);x=np.repeat(x,3,axis=0)
 # projective normalized homogeneous coordinates; use local unit tangent
 # bases perpendicular to x,y, avoid affine pivots and Jacobian weights.
 def tangent(z):
  _,_,v=np.linalg.svd(z.conj()[:,None,:],full_matrices=True)
  return v[:,1:,:].conj().transpose(0,2,1)
 X=tangent(x);Y=tangent(y)
 dx=3*x*x;dx[:,0]*=c;dy=3*y*y
 for i in [1,2,3]:
  j,k=[a for a in [1,2,3] if a!=i];dx[:,i]+=tx*x[:,j]*x[:,k];dy[:,i]+=ty*y[:,j]*y[:,k]
 J=np.zeros((len(x),3,6),complex)
 J[:,0,:3]=np.einsum('ni,nij->nj',dx,X)
 J[:,1,3:]=np.einsum('ni,nij->nj',dy,Y)
 J[:,2,:3]=np.einsum('ni,nij->nj',y@M.T,X)
 J[:,2,3:]=np.einsum('ni,nij->nj',x@M,Y)
 # Cauchy-Binet: det(JJ†)* coefficient det restricted
 # (s omega_x+omega_y) at s² = sum |minor|² for eliminated
 # coordinates containing one x and two y. Fubini-Study orthonormal frames.
 import itertools as it
 minors=[(i,j,k) for i in range(3) for j,k in it.combinations(range(3,6),2)]
 den=sum(abs(np.linalg.det(J[:,:,m]))**2 for m in minors)
 # normalized homogeneous residue norm: scaling degrees sum to4 in
 # each projective factor, unit homogeneous coordinates -> no extra factors.
 assert np.all(den>0)
 return (1/den).reshape(N,9).mean(axis=1)
base=sample(0,'diag')
print('cuts',N,'base mean',base.mean(),'ESS',base.sum()**2/(base@base),flush=True)
# Mixed complex derivative -1/4 (d_x²+d_y²) log integral.
for mode in ['trivial','diag','xyz','yxyz']:
 for h in [.04,.08,.16]:
  v=np.array([base,sample(h,mode),sample(-h,mode),sample(1j*h,mode),sample(-1j*h,mode)])
  est=[]
  for j in range(10):
   m=v[:,j*(N//10):(j+1)*(N//10)].mean(axis=1);z=np.log(m);est.append(-(z[1:].sum()-4*z[0])/(4*h*h))
  z=np.log(v.mean(axis=1));g=-(z[1:].sum()-4*z[0])/(4*h*h)
  print(mode,'h',h,'WP diagonal',g,'group SE',np.std(est,ddof=1)/np.sqrt(10),'block range',min(est),max(est),flush=True)
print('PASS independent differentiated norm pipeline; judge trivial control and convergence before use')
