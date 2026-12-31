#!/usr/bin/env python3
"""Soft exact-coboundary theta phase on a real Wilson compact cube."""
import itertools as it, json, math
import numpy as np
from scipy.sparse import diags,csr_matrix,coo_matrix
from scipy.sparse.linalg import eigsh,cg,LinearOperator

def cube():
    V=list(it.product(range(2),repeat=3));edges=[]
    for x in V:
        for a in range(3):
            if not x[a]:
                y=list(x);y[a]=1;edges.append((x,tuple(y)))
    C=[]
    for a in range(3):
        u,v=(a+1)%3,(a+2)%3
        for side in range(2):
            x=[0]*3;x[a]=side;p=[tuple(x)]
            x[u]=1;p.append(tuple(x));x[v]=1;p.append(tuple(x));x[u]=0;p.append(tuple(x));p.append(p[0])
            row=np.zeros(len(edges),dtype=int)
            for x,y in zip(p,p[1:]):
                if (x,y) in edges:row[edges.index((x,y))]+=1
                else:row[edges.index((y,x))]-=1
            C.append(row*(2*side-1))
    C=np.array(C);assert np.all(C.sum(0)==0);return C
C=cube();G=C[:5]@C[:5].T;J=np.linalg.solve(G,C[:5]);P=C[:5].T@J
assert np.max(abs(P@P-P))<1e-12
lam,V=np.linalg.eigh(C.T@C);F=np.column_stack([V[:,np.argmin(abs(lam-k))] for k in [4,6]])
assert np.max(abs(P@F-F))<1e-12

def ground(R,K):
    n=np.indices((2*R+1,)*5,dtype=np.int16).reshape(5,-1).T-R
    n=n[(np.maximum(n.max(1),0)-np.minimum(n.min(1),0))<=R]
    N=len(n);E=n@C[:5];Q=(E**2).sum(1)/2
    b=2*R+1;p=b**np.arange(5);ids=(n+R)@p
    lookup=np.full(b**5,-1,dtype=int);lookup[ids]=np.arange(N)
    T=csr_matrix((N,N))
    for step in np.concatenate([np.eye(5,dtype=int),-np.ones((1,5),dtype=int)]):
        q=n+step;valid=np.flatnonzero(np.max(abs(q),axis=1)<=R)
        dst=lookup[(q[valid]+R)@p];src=valid[dst>=0];dst=dst[dst>=0]
        X=coo_matrix((np.ones(len(src)),(dst,src)),shape=(N,N)).tocsr()
        T+=(X+X.T)*.5
    H=diags(Q)-K*T
    v0=np.exp(-Q/(2*math.sqrt(K+1)));v0/=np.linalg.norm(v0)
    e,v=eigsh(H,k=1,which='SA',tol=2e-12,v0=v0);psi=v[:,0];A=H-diags(np.full(N,e[0]))
    Lop=LinearOperator((N,N),matvec=lambda z:A@z+psi*(psi@z))
    opt=[]
    for f in F.T:
        z=(E@f)*psi;z-=psi*(psi@z)
        u,info=cg(Lop,z,rtol=2e-11,atol=1e-12);assert info==0
        opt.append(2*float(z@u))
    return n,psi,opt

def theta(b,s,rad):
    # Posterior over exact integer-coboundary lifts, not independent plaquette lifts.
    shifts=np.array(list(it.product(range(-rad,rad+1),repeat=5)))@J*(2*np.pi)
    sl=np.sum(shifts**2,axis=1);sf=shifts@F
    x=b@J;res=[];means=[]
    for st in range(0,len(x),128):
        z=x[st:st+128]
        d=sl[None,:]+2*z@shifts.T
        logp=-d/(2*s*s);logp-=logp.max(1,keepdims=True)
        p=np.exp(logp);p/=p.sum(1,keepdims=True)
        a=p@shifts;af=p@sf
        # Cov(X, X·f) for each chosen polarization.
        COV=np.stack([ (p*sf[:,i])@shifts-a*af[:,i,None] for i in range(2)],axis=2)
        res.append(F[None,:,:]-COV/(s*s))
        means.append(z@F+af)
    return np.concatenate(res),np.concatenate(means)

def estimate(K,R,seed=71):
    n,psi,opt=ground(R,K);M=16
    grid=2*np.pi*(np.arange(M)+.5)/M-np.pi
    arr=np.zeros((M,)*5,dtype=complex)
    np.add.at(arr,tuple((n%M).T),psi*np.exp(1j*grid[0]*n.sum(1)))
    prob=abs(np.fft.ifftn(arr)*M**5)**2/M**5
    assert abs(prob.sum()-1)<1e-10
    rng=np.random.default_rng(seed);inds=rng.choice(M**5,6144,p=prob.ravel())
    b=grid[np.array(np.unravel_index(inds,(M,)*5)).T]
    rows=[]
    for s in [.35,.5,.65,.8,1.0]:
        grad,mean=theta(b,s,2)
        z=np.einsum('aij,ij->aj',grad,F);norm=np.sum(grad**2,axis=1)
        gain=z.mean(0)**2/norm.mean(0)
        # independent batch estimate of uncertainty; ratios are nonlinear.
        g_batch=np.array([x.mean(0)**2/y.mean(0) for x,y in zip(np.split(z,12),np.split(norm,12))])
        # verify local derivative numerically using eight random points, two f directions.
        err=0.
        for j in range(2):
            db=(C[:5]@F[:,j])*1e-5
            plus=theta(b[:8]+db,s,2)[1];minus=theta(b[:8]-db,s,2)[1]
            finite=(plus-minus)/(2e-5)
            exact=np.einsum('aij,i->aj',grad[:8],F[:,j])
            err=max(err,float(abs(finite-exact).max()))
        # radius3 comparison at 64 samples, and explicit angle periodicity.
        big,mb=theta(b[:64],s,3);raderr=float(abs(big-grad[:64]).max())
        shift=np.array([2*np.pi,0,0,0,0]);per,mp=theta(b[:8]+shift,s,3)
        gt,mt=theta(b[:8],s,3);period=max(float(abs(per-gt).max()),float(abs(mp-mt).max()))
        assert err<3e-7 and raderr<1e-6 and period<1e-7,(K,s,err,raderr,period)
        rows.append(dict(sigma=s,gain=gain.tolist(),batch_standard_error=(g_batch.std(0,ddof=1)/math.sqrt(12)).tolist(),mean_derivative=z.mean(0).tolist(),norm_sq=norm.mean(0).tolist(),fd_res=err,rad_res=raderr,period_res=period))
    return dict(K=K,R=R,N=len(n),optimal_gain=opt,samples=len(b),cases=rows)

def quadrature(K,R,opt_sigmas):
    n,psi,opt=ground(R,K);ret=[]
    for M in ([12,16] if R<=4 else [14,16]):
        grid=2*np.pi*(np.arange(M)+.5)/M-np.pi
        arr=np.zeros((M,)*5,dtype=complex)
        np.add.at(arr,tuple((n%M).T),psi*np.exp(1j*grid[0]*n.sum(1)))
        prob=(abs(np.fft.ifftn(arr)*M**5)**2/M**5).ravel()
        assert abs(prob.sum()-1)<1e-10
        ids=np.argsort(prob)[::-1];cut=np.searchsorted(np.cumsum(prob[ids]),1-1e-10)+1
        ids=ids[:cut];w=prob[ids];b=grid[np.array(np.unravel_index(ids,(M,)*5)).T]
        for sigma in opt_sigmas:
            zacc=np.zeros(2);nacc=np.zeros(2)
            for idx in range(0,len(b),4096):
                grad,_=theta(b[idx:idx+4096],sigma,1);ww=w[idx:idx+4096]
                zacc+=ww@np.einsum('aij,ij->aj',grad,F)
                nacc+=ww@np.sum(grad**2,axis=1)
            gain=zacc**2/nacc
            # samples include both high and near-cut angles to test radius-1 summation.
            g,_=theta(b[np.linspace(0,len(b)-1,512,dtype=int)],sigma,1)
            gg,_=theta(b[np.linspace(0,len(b)-1,512,dtype=int)],sigma,2)
            ret.append(dict(M=M,sigma=sigma,retained_mass=float(w.sum()),points=len(b),gain=gain.tolist(),radius_probe_error=float(abs(g-gg).max())))
    return dict(K=K,R=R,optimal_gain=opt,cases=ret)

if __name__=='__main__':
    print(json.dumps(dict(G=G.tolist(),tests=[estimate(K,R) for K,R in [(.1,3),(1,4),(10,6)]],deterministic=[quadrature(1,4,[.8,1.]),quadrature(10,6,[.8,1.])]),indent=2))
