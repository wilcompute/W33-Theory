"""Exact quartet transfer map and spatial three-cell test; bright/dark obstruction."""
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement,product
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
import json

def exact_map():
    U=np.zeros((256,16),dtype=np.int64);A=U.copy()
    for x in range(16):U[x,x]=U[x+240,x]=1;A[x,x]=1;A[x+240,x]=-1
    T=np.zeros((256,256),dtype=np.int64)
    for m in range(256):
        for i in range(4):
            if ((m>>i)^(m>>(i+4)))&1:
                T[m^(1<<i)^(1<<(i+4)),m]=(-1)**((m&((1<<(i+4))-(1<<(i+1)))).bit_count())
    assert np.array_equal(U.T@T@T@U,4*np.eye(16,dtype=int))
    B=T@T@U;P2=np.diag([(m>>4).bit_count()==2 for m in range(256)]).astype(int)
    X=B.T@P2@B;Y=B.T@A@A.T@B
    assert not np.any(X%2) and not np.any(Y%4);X//=2;Y//=4
    assert np.array_equal(np.diag(X),[12 if n.bit_count() in (0,4) else 4 if n.bit_count()==2 else 6 for n in range(16)])
    assert np.array_equal(np.diag(Y),[4 if n.bit_count() in (0,4) else 0 if n.bit_count()==2 else 1 for n in range(16)])
    assert X[0,15]==X[15,0]==12 and np.count_nonzero(X-np.diag(X.diagonal()))==2
    assert np.array_equal(Y,np.diag(Y.diagonal()))
    def step(a,b,c):return ((18/b+3/c)/a**2,(20/b+4/c)/a**2,24/(a*a*b))
    assert step(F(1),F(8,7),F(8,7))==(F(147,8),F(21),F(21))
    trajectories=[]
    for x,y in [(F(1,10),F(5)),(F(2),F(1)),(F(7),F(1,7)),(F(1),F(1))]:
        r0=x/y;rr=[]
        for n in range(9):
            assert x/y==1+(r0-1)/6**n
            rr.append([float(x),float(y)])
            a,b,c=step(F(1),x,y);x,y=b/a,c/a
        trajectories.append(rr)
    return dict(X_diagonal=X.diagonal().tolist(),X_0_15=12,Y_diagonal=Y.diagonal().tolist(),
        fixed_shape=['1','8/7','8/7'],contraction='1/6',scale='147/8 * t^4 / a^3',trajectories=trajectories)

def make(L,diff,edges,onsite):
    occ=[[sum(1<<i for i in a) for a in combinations(range(L),k)] for k in range(L+1)]
    bs=[]
    for n in range(L+1):
        ns=[n+x for x in diff]
        if min(ns)<0 or max(ns)>L:continue
        bs.extend(sum(v<<(L*f) for f,v in enumerate(a)) for a in product(*(occ[k] for k in ns)))
    ix={m:i for i,m in enumerate(bs)};rr=[];cc=[];vv=[]
    for j,m in enumerate(bs):
        diag=0.
        for f in range(4):
            for i,k,t in edges:
                a=1<<(L*f+i);b=1<<(L*f+k)
                if bool(m&a)!=bool(m&b):
                    lo,hi=sorted((a,b));sg=(-1)**((m&(hi-2*lo)).bit_count())
                    rr.append(ix[m^a^b]);cc.append(j);vv.append(t*sg)
        for i,(a,b,c) in onsite.items():
            inds=[L*f+i for f in range(4)];mask=sum(1<<k for k in inds)
            n=(m&mask).bit_count();diag+=[c/2,a,b,a,c/2][n]
            if n in (0,4):
                y=m;sg=1
                for k in (inds if n else inds[::-1]):
                    sg*=(-1)**((y&((1<<k)-1)).bit_count());y^=1<<k
                rr.append(ix[y]);cc.append(j);vv.append(-c/2*sg)
        rr.append(j);cc.append(j);vv.append(diag)
    H=coo_matrix((vv,(rr,cc)),shape=(len(bs),len(bs))).tocsr()
    assert (H-H.T).nnz==0
    return H,bs,ix

def low(H,k=1):
    if H.shape[0]<=max(64,k+1):
        e,u=np.linalg.eigh(H.toarray());return e[:k],u[:,:k]
    e,u=eigsh(H,k=k,which='SA',tol=1e-12,v0=np.random.default_rng(93).normal(size=H.shape[0]))
    i=np.argsort(e);assert np.max(np.linalg.norm(H@u[:,i]-u[:,i]*e[i],axis=0))<1e-8
    return e[i],u[:,i]
def scan():
    # 3-cell, 12-mode actual microscopic model; bath at site0.
    # Compare chain and star with the same edge magnitudes.
    rows=[];t1=.4;onsite={0:(1.,8/7,8/7)}
    for t2 in (.02,.05,.1,.2,.4):
        for geo in ('chain','star'):
            edges=[(0,1,t1),(1 if geo=='chain' else 0,2,t2)]
            H,bs,_=make(3,(0,0,0,0),edges,onsite);e,u=low(H,2);E=e[0]
            comps=[]
            for c in combinations_with_replacement(range(4),3):
                if not any(c):continue
                G,_,_=make(3,(0,)+c,edges,onsite);comps.append(float(low(G)[0][0]))
            gap=float(min(e[1],*comps)-E)
            H1,_,ix=make(3,(1,0,0,0),edges,onsite);v,w=low(H1, min(5,H1.shape[0]))
            weights=[]
            for site in range(3):
                p=np.zeros(H1.shape[0])
                for j,m in enumerate(bs):
                    if not m>>site&1:p[ix[m|1<<site]]=u[j,0]*(-1)**((m&((1<<site)-1)).bit_count())
                z=(w.T@p)**2
                weights.append(float(z[abs(v-v[0])<1e-8].sum()))
            if geo=='star':assert abs(gap)<1e-8
            else:assert gap>1e-9,(t2,gap)
            rows.append(dict(geometry=geo,t1=t1,t2=t2,global_gap=gap,fermion_gap=float(v[0]-E),lowest_pole_weights=weights))
    return rows

def dark():
    # For m free cells and b baths, hopping amplitude matrix A has rank r.
    # A unitary change of free-cell basis gives m-r decoupled free modes per flavor.
    rows=[]
    for b,m in ((1,2),(1,4),(2,4),(3,3)):
        A=np.random.default_rng(b*100+m).normal(size=(b,m));u,s,v=np.linalg.svd(A,full_matrices=True);r=np.linalg.matrix_rank(A)
        assert np.linalg.norm(A@v[r:].T)<1e-12
        rows.append(dict(baths=b,free_cells=m,rank=int(r),dark_modes_32_flavors=32*(m-int(r)),zero_energy_degeneracy_power_of_two=32*(m-int(r))))
    return rows

if __name__=='__main__':print(json.dumps(dict(exact_map=exact_map(),spatial=scan(),dark=dark(),
    scope='four-flavor actual finite interacting chain and star; exact fourth-order map, numerical finite spectra; no full 32-mode Wilson slab or thermodynamic chiral removal'),indent=2))
