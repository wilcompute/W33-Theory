"""Sharp single-sector normalization tradeoff and common metric lower bounds."""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize_scalar
from itertools import permutations

def cubic(g):
    T=np.zeros((3,3,3),complex)
    for p in permutations(range(3)):T[p]=1
    T[2,2,2]=g
    return T

def normalize(g,K):
    e,V=eigh(K)
    F=(V/np.sqrt(e))@V.conj().T
    assert np.allclose(F.conj().T@K@F,np.eye(3))
    return np.einsum('ijk,ia,jb,kc->abc',cubic(g),F,F,F)

def witness(a,b,c,g):
    # a>=b>=c, a >= (1+g)b+c. The raw eigenvalues are A,-b,-c.
    A=(1+g)*b+c
    k=a/A
    x=np.sqrt((A-b)*(b+c)/2)
    h=np.array([x,x,b])
    M=(cubic(g)@h).real
    eig,V=eigh(M)
    assert np.allclose(eig,[-b,-c,A])
    K=np.eye(3)+(1/k-1)*np.outer(V[:,-1],V[:,-1])
    T=normalize(g,K)
    e,U=eigh(K)
    hp=((U*np.sqrt(e))@U.T)@h
    scale=np.linalg.norm(hp)
    Y=T@(hp/scale)
    assert np.allclose(np.linalg.svd(Y,compute_uv=False)*scale,[a,b,c])
    return dict(g=g,condition=k,K=K.tolist(),unit_higgs=(hp/scale).tolist(),
                normalized_matrix=Y.real.tolist(),sector_scale=scale)

def mixing(x,y,z,delta):
    a,b,c=np.sqrt(1-np.square([x,y,z]))
    r=z*np.exp(1j*delta)
    return np.array([[1,0,0],[0,b,y],[0,-y,b]])@np.array([[c,0,r.conjugate()],[0,1,0],[-r,0,c]])@np.array([[a,x,0],[-x,a,0],[0,0,1]])

def common(u,d,V):
    X=np.diag([-u[0],-u[1],u[2]])
    Z=V@np.diag([-d[0],-d[1],d[2]])@V.conj().T
    def bound(t):
        eig=np.linalg.eigvalsh(t*X+(1-t)*Z)
        return np.maximum(eig,0).sum()/np.maximum(-eig,0).sum()
    t=minimize_scalar(lambda t:-bound(t),bounds=(0,1),method='bounded',
                      options={'xatol':1e-14}).x
    from numpy.polynomial import Polynomial as P
    from itertools import combinations
    from scipy.optimize import minimize
    p=[v/np.sqrt(x) for v,x in zip([P([1,0,-1]),P([1j,0,1j]),P([0,2])],u)]
    M=V.conj()@np.diag(d)@V.conj().T
    poly=sum(p[i]*p[j]*M[i,j] for i in range(3) for j in range(3))
    points=np.array([[v(x) for v in p] for x in poly.roots()]).T
    points/=np.linalg.norm(points,axis=0)
    assert points.shape==(3,4)
    def solve(ids):
        B=points[:,ids]
        def cond(log):
            return np.linalg.cond(B*np.exp(np.r_[0,log]))**2
        opt=minimize(cond,[0.,0.],method='Nelder-Mead',options={'xatol':1e-10,'fatol':1e-9})
        S=B*np.exp(np.r_[0,opt.x])
        K=S.conj().T@S
        # A lower certificate from the extreme right singular vectors.
        _,s,R=np.linalg.svd(S)
        ratio=np.abs(R[-1])**2/np.abs(R[0])**2
        lower=cond(opt.x)*ratio.min()
        # For a further scaling D, cond(SD)^2 >= cond(S)^2
        # times ||D^-1 v_min||^2 / ||D^-1 v_max||^2.
        assert lower<=cond(opt.x)*(1+1e-6)
        directions=[]
        for Y in (np.diag(u),M):
            raw=S.T@Y@S
            h=np.array([raw[1,2],raw[0,2],raw[0,1]])
            assert np.allclose(cubic(0)@h,raw,atol=1e-11)
            assert np.allclose(np.linalg.inv(S).T@(cubic(0)@h)@np.linalg.inv(S),Y,atol=1e-9)
            directions.append(dict(h=h.tolist(),norm=np.linalg.norm(S@h)))
        return dict(ids=ids,upper=cond(opt.x),lower=lower,S=S.tolist(),K=K.tolist(),higgs=directions)
    triples=[solve(i) for i in combinations(range(4),3)]
    best=min(x['upper'] for x in triples)
    low=min(x['lower'] for x in triples)
    print(best,low)
    return dict(triples=triples,best=best,low=low,up=bound(1),down=bound(0),mixed=bound(t),weight=t)

def run():
    a=[.00001,.004,1.]
    b=[.001,.02,1.]
    V=mixing(.225,.041,.0036,1.2)
    pairs=dict(quark_like=common(a,b,V),equal_spectra=common(a,a,V),
               lepton_like=common([.00029,.059,1],[.03,.175,1],mixing(.55,.75,.15,3.9)))
    for j in range(24):
        phase=np.random.default_rng(j).uniform(-np.pi,np.pi,6)
        J=np.exp(1j*phase[:3,None])*V*np.exp(1j*phase[3:])
        assert np.allclose(abs(J),abs(V))
        pairs["phase_"+str(j)]=common(a,b,J)
        pairs["phase_"+str(j)]["phase"]=phase.tolist()
    out={}
    for name,(c,m,t) in zip(['up','down','charged','neutral'],[a,b,[.00029,.059,1],[.03,.175,1]]):
        g=(t-c)/m-1
        out[name]=[witness(t,m,c,g*f) for f in [0,.5,1]]
    rng=np.random.default_rng(23)
    def random(shape):return rng.normal(size=shape)+1j*rng.normal(size=shape)
    for _ in range(1024):
        R=random((3,3))
        K=R.conj().T@R+.2*np.eye(3)
        g=complex(random(()))
        T=normalize(g,K)
        h=random(3)
        M=T@h
        s=np.linalg.svd(M,compute_uv=False)
        assert s[0]<=np.linalg.cond(K)*((1+abs(g))*s[1]+s[2])+1e-10
        w,U=eigh(K)
        W=(U*np.sqrt(w))@U.conj().T
        raw=W.T@M@W
        L=np.linalg.svd(M)[2].conj().T
        costs=np.diag(L.conj().T@K@L).real*s
        assert costs[0]<=sum(costs[1:])+abs(raw[2,2])+1e-10
    assert all(v["low"]>0 for v in pairs.values())
    print("range",min(v["best"] for k,v in pairs.items() if k.startswith("phase")),max(v["best"] for k,v in pairs.items() if k.startswith("phase")))
    return dict(witnesses=out,common=pairs,tests=1024)
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2,default=lambda z:[z.real,z.imag])+'\n')
