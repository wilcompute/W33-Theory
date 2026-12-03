import numpy as np,json
from itertools import product
pairs=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]
B=[]
for i,j in pairs:
 a=np.zeros((3,3));a[i,j]=a[j,i]=1;B.append(a)
M=np.diag([1 if i==j else 2 for i,j in pairs]);sqrtM=np.sqrt(M);invM=np.diag(1/np.diag(sqrtM))
def C(q):
 r=q@q;return np.array([r*np.trace(h)-q@h@q for h in B])[None,:]
def G(q):
 return np.array([[q[i]*(j==a)+q[j]*(i==a) for a in range(3)] for i,j in pairs])
def tt(q):
 _,_,v=np.linalg.svd(np.vstack([G(q).T@M,C(q)])@invM,full_matrices=True)
 return invM@v[-2:].T
def ph(k):
 q=2*np.sin(k/2);s=np.cos(k[0]/2);R=np.diag([1,s,s,s*s,s*s,s*s])
 e=np.array([0,0,0,q[2]**2,-2*q[1]*q[2],q[1]**2])
 R+=np.outer([-1,0,0,1,0,1],e)/8
 return q,s,R
rng=np.random.default_rng(20261202);rows=[];maxg=maxc=maxpair=0;minsing=1e9;maxsing=0
for L in [4,8,16]:
 vals=[];err=[]
 for n in product(range(L),repeat=3):
  if n==(0,0,0):continue
  # coarse momentum p all axes; only axis 0 is doubled, fine k=p/2 along axis 0
  p=2*np.pi*np.array(n)/L;p=(p+np.pi)%(2*np.pi)-np.pi;k=p.copy();k[0]/=2
  qc=2*np.sin(p/2);qc[0]/=2
  H=tt(qc);blocks=[]
  for alias in [0,1]:
   kk=k.copy();kk[0]+=alias*np.pi;q,s,R=ph(kk);qq=q.copy();qq[0]*=s
   # q_c has fixed coarse branch, equals qq even for alias.
   qca=qc.copy();qca[0]*=(-1)**alias
   assert np.max(abs(qq-qca))<1e-12
   Ha=np.diag([1,(-1)**alias,(-1)**alias,1,1,1])@H
   P=np.diag([s,s*s,s*s]);maxg=max(maxg,np.max(abs(G(q)@P-R@G(qca))));maxc=max(maxc,np.max(abs(C(q)@R-C(qca))))
   T=tt(q);blocks.append(T.T@M@R@Ha/np.sqrt(2))
  J=np.vstack(blocks);sv=np.linalg.svd(J,compute_uv=False);minsing=min(minsing,sv[-1]);maxsing=max(maxsing,sv[0]);vals.append(sv[-1])
  P=J@np.linalg.inv(J.T@J);maxpair=max(maxpair,np.max(abs(J.T@P-np.eye(2))))
 rows.append(dict(L=L,min_singular=float(min(vals)),max_singular=float(maxsing)))
print('RESULT '+json.dumps(dict(rows=rows,gauge_residual=float(maxg),curvature_residual=float(maxc),canonical_pairing_residual=float(maxpair),min_singular=float(minsing),scope='One-axis anisotropic real refinement, centered modes; projected TT physical quotient and dual momentum map (nonlocal). Homogeneous sector omitted. Not full local symplectic wavelet circuit.')),flush=True)
