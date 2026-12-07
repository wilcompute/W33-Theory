import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
for n in [3,4,5,6,7]:
 U,J,t,g=1.,2.,.6,.35
 nr=3**(n-1); nq=1<<n; k=np.arange(nq*nr,dtype=int)
 b=k//nr; c=k%nr
 q=np.array([(b>>j)&1 for j in range(n)]).T
 a=np.array([(c//3**j)%3-1 for j in range(n-1)]).T
 ap=np.pad(a,((0,0),(1,1))); F=q+ap[:,:-1]-ap[:,1:]
 assert F.min()>=-2 and F.max()<=3
 assert np.array_equal(F+ap[:,1:]-ap[:,:-1],q)
 parity=(nq-1-b)*nr+(nr-1-c)
 rows=[]; cols=[]; vals=[]
 for j in range(n):
  rows.append(k); cols.append((b^(1<<j))*nr+c); vals.append(np.full(k.size,-t))
 for j in range(n-1):
  m=k[a[:,j]<1]; p=m+3**j
  assert np.array_equal(q[m],q[p])
  assert np.all(F[p,j]-F[m,j]==-1) and np.all(F[p,j+1]-F[m,j+1]==1)
  rows.extend([m,p]); cols.extend([p,m]); vals.extend([np.full(m.size,-g)]*2)
 H0=coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(k.size,k.size)).tocsr()
 for W in [0.,.2,.65]:
  d=J*np.sum(abs(np.diff(q)),axis=1)+U*np.sum(a*a,axis=1)+W*np.sum((F-.5)**2,axis=1)
  assert np.array_equal(d,d[parity])
  H=H0+diags(d)
  e,V=eigsh(H,k=4,which='SA',tol=1e-11,v0=np.random.default_rng(181).normal(size=k.size))
  idx=np.argsort(e); e=e[idx]; V=V[:,idx]
  assert np.allclose(np.sum(V*V[parity,:],axis=0)[:2],[1,-1],atol=1e-7)
  var=np.sum(V[:,0]**2*np.mean(a*a,axis=1))
  print(n,k.size,W,*[f'{x:.12g}' for x in [e[1]-e[0],e[2]-e[0],var,np.max(np.abs(H@V-V*e))]])
