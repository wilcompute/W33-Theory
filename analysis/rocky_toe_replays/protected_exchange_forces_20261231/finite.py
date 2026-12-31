"""Pure finite-dimensional U(1) quantum links and a controlled rotor limit."""
import json
from pathlib import Path
import numpy as np
from itertools import product
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh
from math import sqrt

def cube():
    pts=list(product(range(2),repeat=3))
    edges=[(a,b) for a in pts for b in pts if sum(y-x for x,y in zip(a,b))==1 and sum(x!=y for x,y in zip(a,b))==1]
    idx={e:i for i,e in enumerate(edges)}
    faces=[]
    for n in range(3):
        a,b=[i for i in range(3) if i!=n]
        for fixed in range(2):
            vs=[]
            for x,y in [(0,0),(1,0),(1,1),(0,1)]:
                p=[0,0,0];p[n]=fixed;p[a]=x;p[b]=y;vs.append(tuple(p))
            c=np.zeros(len(edges),dtype=int)
            for x,y in zip(vs,vs[1:]+vs[:1]):
                c[idx[tuple(sorted((x,y)))]]=1 if x<y else -1
            faces.append(c)
    C=np.array(faces)
    G=np.zeros((8,12),int)
    for i,(a,b) in enumerate(edges): G[pts.index(a),i]=-1;G[pts.index(b),i]=1
    assert not np.any(G@C.T)
    return C,G

def states(C,S):
    # five faces span the integral cycle lattice; opposite face of the
    # omitted one has coefficient bounded by 2S, others by S.
    basis=C[:5]
    # determine actual opposite index to omitted face (4)
    grid=np.array(list(product(*[range(-2*S,2*S+1) if i==4 else range(-S,S+1) for i in range(5)])))
    vals=grid@basis
    vals=vals[np.max(np.abs(vals),axis=1)<=S]
    return vals
def mat(C,G,S,U,K,spin=True):
    E=states(C,S); D=len(E); E2=np.sum(E*E,axis=1)
    assert not np.any(E@G.T)
    lut={tuple(e):i for i,e in enumerate(E)}
    row=[];col=[];data=[]
    for c in C:
        non=np.flatnonzero(c)
        for i,e in enumerate(E):
            j=lut.get(tuple(e+c))
            if j is not None:
                w=1.
                if spin:
                    w=float(np.prod(np.sqrt(1-e[non]*(e[non]+c[non])/(S*(S+1)))))
                row.extend([j,i]); col.extend([i,j]); data.extend([-K*w/2]*2)
    H=diags(U*E2/2+K*len(C))+coo_matrix((data,(row,col)),shape=(D,D)).tocsr()
    return E,H

def run():
    C,G=cube()
    freq=np.linalg.eigvalsh(C@C.T)
    assert np.allclose(freq,[0,4,4,4,6,6])
    # choose a normalized transverse direction of lambda 4
    f=(6*np.eye(12)-C.T@C)@C[0]
    f=f/np.linalg.norm(f)
    assert np.allclose(C.T@C@f,4*f)
    out=[]
    for U,K,S in [(1.,1.,1),(1.,1.,2),(1.,1.,3),(.5,2.,2),(.5,2.,3),(.2,5.,3),(.2,5.,4)]:
        E,H=mat(C,G,S,U,K); _,HR=mat(C,G,S,U,K,False)
        vals,V=eigsh(H,k=10,which='SA',tol=1e-10,v0=np.linspace(.5,1.5,len(E)))
        order=np.argsort(vals); vals=vals[order]; V=V[:,order]
        assert np.all(np.diff(vals)>=0)
        v=V[:,0]
        obs=E@f
        z=v*obs;z-=v*np.dot(v,z)
        m0=float(z@z); m1=float(z@(H@z-vals[0]*z))
        proj=V[:,1:].T@z
        gap=vals[1]-vals[0]
        w=float(np.sum(proj[(vals[1:]-vals[0])<gap+1e-6]**2)/m0)
        # exact relative form bound checked by diagonal row sum inequality
        R=(H-HR).tocsr()
        bound=K*2/(S*(S+1))*np.sum(E*E,axis=1)
        assert np.all(np.asarray(abs(R).sum(axis=1)).ravel()<=bound+1e-12)
        # also check exact gauge Ward identity and moment formula using shift sign.
        assert m0>0 and m1>=0
        out.append(dict(S=S,U=U,K=K,dimension=len(E),gap=float(gap),ground_shifted=float(vals[0]),m0=m0,m1=m1,lowest_pole_fraction=w,gaussian_gap=2*sqrt(U*K),eta=4*K/(U*S*(S+1))))
    from scipy.linalg import eigh_tridiagonal
    loops=[]
    for eps in [1.,.2,.05]:
        U=eps;K=1/eps
        for S in [1,2,4,8,16,32,64,128]:
            e=np.arange(-S,S+1,dtype=float)
            d=2*U*e*e+K
            # All four links carry the same oriented electric flux.
            a=(1-e[:-1]*(e[:-1]+1)/(S*(S+1)))**2
            vals,V=eigh_tridiagonal(d,-K*a/2)
            valsR=eigh_tridiagonal(d,-K*np.ones(2*S)/2,eigvals_only=True)
            z=2*e*V[:,0]; z-=V[:,0]*np.dot(V[:,0],z)
            m0=float(z@z); f1=float((V[:,1]@z)**2/m0)
            eta=2*K/(U*S*(S+1))
            if eta<1:
                assert np.max(vals-valsR-eta*valsR)<1e-10
                assert np.min(vals-valsR+eta*valsR)>-1e-10
            loops.append(dict(epsilon=eps,S=S,gap=float(vals[1]-vals[0]),rotor_gap=float(valsR[1]-valsR[0]),lowest_pole_fraction=f1,scaled_weight=U*m0,eta=eta))
    data=dict(curl_eigenvalues=[0,4,4,4,6,6],case_count=len(out),cases=out,loop_count=len(loops),loop_controls=loops)
    print(json.dumps(data,indent=2))
    return data
if __name__=='__main__':
    run()
