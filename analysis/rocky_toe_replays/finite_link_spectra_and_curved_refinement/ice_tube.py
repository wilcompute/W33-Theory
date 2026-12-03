#!/usr/bin/env python3
"""A thin periodic 2×2×L torus; projected spectrum from exact active-component CSR."""
import numpy as np,sys,subprocess
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh_tridiagonal
L=int(sys.argv[2])
if L<=3:
    r=[list(map(int,s.split())) for s in subprocess.run([sys.argv[1],str(L)],capture_output=True,text=True,check=True).stdout.splitlines()]
    n=len(r)
    X=np.array([l[:L] for l in r])
    rows=[i for i,l in enumerate(r) for _ in l[L:]]
    cols=[j for l in r for j in l[L:]]
    A=csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(n,n))
else:
    from tempfile import TemporaryFile
    with TemporaryFile() as f:
        subprocess.run([sys.argv[1],str(L),'binary'],stdout=f,check=True)
        f.seek(0)
        n=np.fromfile(f,dtype=np.uint32,count=1).item()
        R=np.fromfile(f,dtype=np.int32).reshape(n,13*L)
    X=R[:,:L].copy()
    c=R[:,L:]
    good=c>=0
    ptr=np.r_[0,good.sum(axis=1).cumsum()]
    indices=c[good]
    A=csr_matrix((np.ones(len(indices)),indices,ptr),shape=(n,n))
    del R,c,good,indices,ptr
print("L",L,"active states",n,flush=True)
data=X@np.exp(2j*np.pi*np.arange(L)/L)/np.sqrt(4*L)
assert (A!=A.T).nnz==0
D=np.asarray(A.sum(axis=1)).ravel()
ev=np.ones(n)/np.sqrt(n)
for v in ((1,.98,.9,.7,0) if L<=3 else (1,.9)):
    H=v*diags(D)-A
    E0,U=(np.array([0.]),ev[:,None]) if v==1 else eigsh(H,k=1,which='SA',tol=1e-10 if L>3 else 1e-11,v0=ev,ncv=12)
    ev=U[:,0]
    u=data*ev
    u-=ev*np.vdot(ev,u)
    S=np.linalg.norm(u)**2; u/=np.sqrt(S)
    prior=0*u; last=0.
    As=[];Bs=[]; Q=[]
    for j in range(min(n-2,40 if L<=3 else 26)):
        Q.append(u.copy())
        w=H@u-E0[0]*u-last*prior
        a=np.vdot(u,w).real
        for vv in Q: w-=vv*np.vdot(vv,w)
        b=np.linalg.norm(w)
        As.append(a)
        if b<1e-12:break
        Bs.append(b)
        prior,u=u,w/b;last=b
    E,Vec=eigh_tridiagonal(As,Bs[:len(As)-1])
    W=abs(Vec[0,:])**2
    # The first visible Lanczos pole, aggregated over any degeneracy; verify residual.
    j=np.where(W>1e-6)[0][0]
    res=(Bs[-1]*abs(Vec[-1,j])) if len(Bs)>=len(As) else 0.
    print(v, 'ground',E0[0],'gap',E[j],'weight',S*W[j],'total',S,
          'first moment/S',As[0],'ritz error',res,flush=True)
