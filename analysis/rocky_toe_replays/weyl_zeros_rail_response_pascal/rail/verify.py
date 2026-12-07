import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh

def matrices(n,U,J,t,g,W):
    nr=3**(n-1)
    nd=2**(n-1)
    x=np.arange(nd*nr)
    d,c=x//nr,x%nr
    z=((d[:,None]>>np.arange(n-1)[None,:])&1)
    b=c[:,None]//(3**np.arange(n-1)[None,:])%3-1
    di=J*z.sum(axis=1)+U*(b*b).sum(axis=1)+2*W*(z*b).sum(axis=1)
    prev=np.pad(b*(1-2*z),((0,0),(1,0)))
    cur=np.pad(b,((0,0),(0,1)))
    di=di+W*((prev-cur)**2).sum(axis=1)
    rows=[]; cols=[]; data=[]
    for j in range(n-1):
        a=x[b[:,j]<1]
        v=a+3**j
        rows.extend([a,v]); cols.extend([v,a]); data.extend([np.full(a.size,-g)]*2)
    for j in range(1,n-1):
        y=((d^((1<<(j-1))+(1<<j)))*nr + c-2*b[:,j]*3**j)
        assert np.array_equal(y[y],x)
        rows.append(x); cols.append(y); data.append(np.full(x.size,-t))
    bulk=coo_matrix((np.concatenate(data),(np.concatenate(rows),np.concatenate(cols))),shape=(x.size,x.size)).tocsr()+diags(di)
    L=coo_matrix((np.ones_like(x),(x,(d^1)*nr+c-2*b[:,0])),shape=bulk.shape).tocsr()
    R=coo_matrix((np.ones_like(x),(x,(d^(1<<(n-2)))*nr+c)),shape=bulk.shape).tocsr()
    T=diags((-1.)**z.sum(axis=1)).tocsr()
    assert (T@bulk@T-bulk).nnz==0
    assert (T@L@T+L).nnz==(T@R@T+R).nnz==0
    # Check diagonal in original variables for both choices of root bit.
    q0=np.pad(np.cumsum(z,axis=1)%2,((0,0),(1,0)))
    for q in (q0,1-q0):
        a=b*(1-2*q[:,:-1]); p=np.pad(a,((0,0),(1,1)))
        F=q+p[:,:-1]-p[:,1:]
        orig=J*z.sum(axis=1)+U*(a*a).sum(axis=1)+W*((F-.5)**2).sum(axis=1)-n*W/4
        assert np.allclose(di,orig)
    return bulk,L,R

def first(H):
    e,V=eigsh(H,k=2,which='SA',v0=np.random.default_rng(181).normal(size=H.shape[0]),tol=1e-12)
    assert np.max(np.abs(H@V-V*e))<1e-9
    return np.sort(e)
 
for U,J,t,g,W in ((1.,2.,.2,.12,.1),(1.,2.,.6,.35,.65)):
    print('U,J,t,g,W',U,J,t,g,W)
    print('n dimension_per_sector parity_split hard_above_doublet +sector_gap -sector_gap')
    for n in range(3,8):
        H,L,R=matrices(n,U,J,t,g,W)
        ep=first(H-t*L-t*R); em=first(H+t*L-t*R)
        print(n,H.shape[0],*(f'{v:.12g}' for v in (em[0]-ep[0],min(ep[1],em[1])-em[0],ep[1]-ep[0],em[1]-em[0])))

# A positive-resolvent replay that sums all shortest histories without permutations.
from scipy.sparse.linalg import spsolve
def shortest_coefficient(n,U,J,g,W):
    nr=3**(n-1); x=np.arange(nr)
    a=x[:,None]//(3**np.arange(n-1)[None,:])%3-1
    p=np.pad(a,((0,0),(1,1)))
    rows=[]; cols=[]
    for j in range(n-1):
        y=x[a[:,j]<1]; z=y+3**j
        rows.extend([y,z]); cols.extend([z,y])
    row=np.concatenate(rows); col=np.concatenate(cols)
    H=coo_matrix((np.full(row.size,-g),(row,col)),shape=(nr,nr)).tocsc()
    H=H+diags(U*(a*a).sum(1)+W*((p[:,:-1]-p[:,1:])**2).sum(1),dtype=float)
    e,V=eigsh(H,k=1,which='SA',tol=1e-13,v0=np.ones(nr))
    phi=V[:,0]*np.sign(V[0,0]); assert np.min(phi)>0
    A=[phi]
    for k in range(1,2**n):
        src=sum(A[k^(1<<j)] for j in range(n) if (k>>j)&1)
        if k+1==2**n:
            ans=float(phi@src)
            assert (2/(J+2*W))**(n-1)-1e-10 <= ans <= (2/(J-2*W))**(n-1)+1e-10
            return ans
        q=np.array([(k>>j)&1 for j in range(n)])
        w=np.diff(q)
        den=H+diags(J*np.abs(w).sum()+2*W*(a@w)-e[0])
        y=spsolve(den.tocsc(),src)
        assert np.linalg.norm(den@y-src)<1e-9
        assert np.min(y)>0
        A.append(y)

print('n, A_n at (U,J,g,W) = (1,2,.35,.65)')
for n in range(3,8):
    print(n, f'{shortest_coefficient(n,1,2,.35,.65):.12g}')
for n in range(3,6):
    assert abs(shortest_coefficient(n,1,2,.35,0)-1)<1e-10

from scipy.optimize import minimize_scalar
print('g scan for n=5 at U=1,J=2,W=.65')
for g in (.01,.1,.35,1.,2.,5.,10.,30.,100.):
    print(g, f'{shortest_coefficient(5,1,2,g,.65):.12g}')
p=minimize_scalar(lambda g:-shortest_coefficient(5,1,2,g,.65),bounds=(.1,10),method='bounded')
assert p.success
print('bounded numerical maximizer',f'{p.x:.9g}',f'{-p.fun:.12g}')

