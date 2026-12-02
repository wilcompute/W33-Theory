import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json
eta=np.diag([-1.,1.,1.,1.])
rows=[]
for L in [8,16,32,64]:
 a=2*np.pi/L;x,y,z=np.meshgrid(*[a*np.arange(L)]*3,indexing='ij')
 u=np.stack([.18*np.sin(x)*np.cos(y)+.09*np.sin(z),.12*np.sin(y),.08*np.sin(z+x),.09*np.cos(x-y)],axis=-1)
 N=1+.3*np.sin(x+y)+.1*np.cos(z);M=.7+.2*np.cos(y+z)+.15*np.sin(x)
 V=np.stack([.3*np.cos(y),.2*np.sin(x+z),.1*np.cos(z)],axis=-1)
 W=np.stack([.2*np.sin(z),.3*np.cos(x),.2*np.sin(y)],axis=-1)
 def D(f,j):return (np.roll(f,-1,axis=j)-np.roll(f,1,axis=j))/(2*a)
 def d(f):return np.stack([D(f,j) for j in range(3)],axis=-1)
 E=d(u);E[...,1:,:]+=np.eye(3)
 g=np.einsum('...ia,ij,...jb->...ab',E,eta,E);gi=np.linalg.inv(g)
 v=np.linalg.solve(E[...,1:,:].swapaxes(-1,-2),E[...,0,:,None])[...,0]
 n=np.concatenate([np.ones(v.shape[:-1]+(1,)),v],axis=-1)/np.sqrt(1-np.sum(v*v,axis=-1))[...,None]
 assert np.max(abs(np.einsum('...i,ij,...j->...',n,eta,n)+1))<1e-12
 def push(v):return np.einsum('...ia,...a->...i',E,v)
 def dn(dX):
  de=d(dX);b=np.einsum('...ia,ij,...j->...a',de,eta,n)
  return -push(np.einsum('...ab,...b->...a',gi,b))
 def de(dX,V):return np.einsum('...ia,...a->...i',d(dX),V)
 def split(Y):return -np.einsum('...i,ij,...j->...',n,eta,Y),np.einsum('...ab,...ib,ij,...j->...a',gi,E,eta,Y)
 def rms(v):return float(np.sqrt(np.mean(np.sum(v*v,axis=-1)))) if v.ndim==4 else float(np.sqrt(np.mean(v*v)))
 NX=N[...,None]*n;MX=M[...,None]*n;VX=push(V);WX=push(W)
 nn=M[...,None]*dn(NX)-N[...,None]*dn(MX)
 nn0,nnv=split(nn)
 # Exact neighbor-weighted metric structure function for the bracket.
 ww=[]
 for j in range(3):
  val=np.zeros_like(N)
  for sig in [-1,1]:
   Nj=np.roll(N,-sig,axis=j);Mj=np.roll(M,-sig,axis=j);nj=np.roll(n,-sig,axis=j)
   dot=np.einsum('...i,ij,...j->...',n,eta,nj)
   val-=sig*(M*Nj-N*Mj)*dot/(2*a)
  ww.append(val)
 exact=np.einsum('...ab,...b->...a',gi,np.stack(ww,axis=-1))
 target=np.einsum('...ab,...b->...a',gi,M[...,None]*d(N)-N[...,None]*d(M))
 assert rms(nn0)<1e-12 and rms(nnv-exact)<1e-12
 vn=N[...,None]*dn(VX)-de(NX,V);vn0,vnv=split(vn)
 vv=de(VX,W)-de(WX,V);vv0,vvv=split(vv)
 vt=-np.einsum('...a,...a->...',V,d(N));wt=np.einsum('...ab,...b->...a',d(V),W)-np.einsum('...ab,...b->...a',d(W),V)
 rows.append(dict(L=L,a=a,min_metric_eigenvalue=float(np.min(np.linalg.eigvalsh(g))),NN_normal=rms(nn0),NN_exact_residual=rms(nnv-exact),NN_metric_derivative_defect=rms(nnv-target),VN_normal_defect=rms(vn0-vt),VN_tangent_defect=rms(vnv),VV_normal_defect=rms(vv0),VV_tangent_defect=rms(vvv-wt)))
print('RESULT '+json.dumps(dict(rows=rows,scope='Supplied spacelike graph embedding into flat Minkowski spacetime; exact finite-dimensional frame change of commuting canonical embedding momenta. Kinematic Lie algebroid closure, no gravitational degrees of freedom or interacting Einstein dynamics.' )),flush=True)
