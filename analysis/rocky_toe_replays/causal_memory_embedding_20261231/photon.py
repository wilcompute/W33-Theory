#!/usr/bin/env python3
"""Exact shortest-string auxiliary covariance and compact flux counterexamples."""
import math,itertools,json
import itertools as it
import numpy as np
from fractions import Fraction
from scipy.sparse import diags,csr_matrix,coo_matrix
from scipy.sparse.linalg import eigsh,cg,LinearOperator

def path_stats(R):
    h=math.ceil(4*math.sqrt(R))
    # y weight on directed edges of monotone shortest paths; sign midpoint if in strip.
    def wt(x,y,i):
        d=x-y;dd=d+(1 if i==0 else -1);m=d+dd
        return (1 if m>0 else -1) if abs(m)<2*h else 0
    norm2=0;mom={}
    for x in range(R+1):
        for y in range(R+1):
            if (x,y)==(0,0):mom[x,y]=(1,0,0)
            else:
                c=s=t=0
                for i in range(2):
                    if (i==0 and x==0) or (i==1 and y==0):continue
                    a,b=(x-1,y) if i==0 else (x,y-1)
                    z=wt(a,b,i);v,u,w=mom[a,b]
                    c+=v;s+=u+z*v;t+=w+2*z*u+z*z*v
                mom[x,y]=(c,s,t)
            if x<R:norm2+=wt(x,y,0)**2
            if y<R:norm2+=wt(x,y,1)**2
    c,s,t=mom[R,R];assert c==math.comb(2*R,R) and s==0
    var=Fraction(t,c*norm2)
    tail=Fraction(2*math.comb(2*R,R+h),c) if h<=R else Fraction(0)
    # count positive-edge pairs m uniformly via Chung-Feller.
    p=Fraction(R//4+1,R+1)-tail
    lower=Fraction(4*R**2,norm2)*max(p,0)**2
    assert var>=lower
    return dict(R=R,h=h,paths=str(c),norm2=norm2,var=float(var),variance_over_sqrt_R=float(var)/math.sqrt(R),lower=float(lower),reflection_tail=float(tail))

def occupation_law(R):
    # count paths by number of positive edges; each even occupation occurs C(2R,R)/(R+1) times.
    A={(0,0):{0:1}}
    for x in range(R+1):
        for y in range(R+1):
            if x==y==0:continue
            out={}
            for i in [0,1]:
                if i==0 and x==0 or i==1 and y==0:continue
                a,b=(x-1,y) if i==0 else (x,y-1);s=(a-b)+(x-y)>0
                for k,v in A[a,b].items():out[k+int(s)]=out.get(k+int(s),0)+v
            A[x,y]=out
    assert set(A[R,R])==set(range(0,2*R+1,2));assert len(set(A[R,R].values()))==1
    return dict(R=R,count_per_occupation=str(next(iter(A[R,R].values()))))

def flux(L):
    R=L//4;N=L**3
    q=np.zeros((L,)*3);q[0,0,0]=-1;q[R,R,0]=1
    w=2*np.pi*np.fft.fftfreq(L)
    lam=sum(np.reshape(4*np.sin(w/2)**2,[L if i==j else 1 for i in range(3)]) for j in range(3))
    pot=np.fft.ifftn(np.divide(np.fft.fftn(q),lam,out=np.zeros_like(np.fft.fftn(q)),where=lam>0)).real
    E=np.array([np.roll(pot,-1,axis=i)-pot for i in range(3)])
    def div(x):return sum(np.roll(x[i],1,axis=i)-x[i] for i in range(3))
    assert np.max(abs(div(E)-q))<1e-10
    J=np.zeros_like(E);J[0,:R,0,0]=1;J[1,R,:R,0]=1
    assert np.max(abs(div(J)-q))==0
    H=J.mean(axis=(1,2,3))[:,None,None,None]
    b=-2*np.pi*(E+H);B0=b+2*np.pi*J
    assert np.max(abs(div(B0)))<1e-10 and np.max(abs(B0.mean(axis=(1,2,3))))<1e-10
    principal=(b+np.pi)%(2*np.pi)-np.pi
    # all shortest strings same harmonic and cross term, test 20 sampled paths.
    rng=np.random.default_rng(12);c0=float(np.sum(b*J));err=0
    for _ in range(20):
        p=np.array([0]*R+[1]*R);rng.shuffle(p);x=[0,0,0];JJ=np.zeros_like(J)
        for i in p:
            JJ[(i,*x)]=1;x[i]+=1
        err=max(err,abs(float(np.sum(b*JJ))-c0))
    assert err<1e-10
    # Uniform energy bound on b via Fourier Green's function, crude shell estimate.
    assert np.sum(b*b)<4*np.pi**2*(26/4+1)
    return dict(L=L,R=R,real_flow_norm2=float(np.sum(E*E)),b_norm2=float(np.sum(b*b)),
        max_angle=float(abs(principal).max()),bad_counts={str(a):int(np.sum(abs(principal)>=a)) for a in [.1,.3,.5,math.pi/3]},
        cross_term_res=float(err),principal_monopoles=int(np.sum(abs(div(principal))>np.pi)))
def cube_local():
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
C=cube_local();G=C[:5]@C[:5].T;J=np.linalg.solve(G,C[:5]);P=C[:5].T@J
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


def actual_local(K,R):
    n,psi,opt=ground(R,K);M=16;grid=2*np.pi*(np.arange(M)+.5)/M-np.pi
    arr=np.zeros((M,)*5,dtype=complex)
    np.add.at(arr,tuple((n%M).T),psi*np.exp(1j*grid[0]*n.sum(1)))
    p=(abs(np.fft.ifftn(arr)*M**5)**2/M**5).ravel()
    assert abs(p.sum()-1)<1e-10
    ang=grid[np.array(np.unravel_index(np.arange(M**5),(M,)*5)).T];ss=ang.sum(1)
    sixth=(-ss+np.pi)%(2*np.pi)-np.pi;q=np.rint((ss+sixth)/(2*np.pi)).astype(int)
    rng=np.random.default_rng(8);ret=[]
    ns=np.array(list(it.product(range(-1,2),repeat=5)))
    for flag in [0,1]:
        mask=(q!=0)==bool(flag);mass=p[mask].sum()
        ids=rng.choice(np.flatnonzero(mask),256,p=p[mask]/mass)
        b=np.column_stack([ang[ids],sixth[ids]])
        x=np.concatenate([b[:,None,:5]+2*np.pi*ns[None,:,:],(b[:,None,5]-2*np.pi*(q[ids,None]+ns.sum(1)[None,:]))[:,:,None]],axis=2)
        assert np.max(abs(x.sum(2)))<1e-12
        for sigma in [.7,1.2]:
            lp=-np.sum(x*x,axis=2)/(2*sigma*sigma);lp-=lp.max(1,keepdims=True)
            pp=np.exp(lp);pp/=pp.sum(1,keepdims=True)
            mean=np.einsum('ab,abi->ai',pp,x);v=x-mean[:,None,:]
            cov=np.einsum('ab,abi,abj->aij',pp,v,v)
            ev=np.linalg.eigvalsh(cov)[:,-1]
            ret.append(dict(defect=bool(flag),mass=float(mass),sigma=sigma,mean_eigmax=float(ev.mean()),max_eigmax=float(ev.max()),samples=len(ids)))
    return dict(K=K,R=R,N=len(n),cases=ret)
if __name__=='__main__':
    out=dict(occupation_checks=[occupation_law(R) for R in range(1,21)],
      paths=[path_stats(R) for R in [8,16,32,64,128,256,512]],flux=[flux(L) for L in [8,12,16,24,32,48,64]],actual_cube=[actual_local(K,R) for K,R in [(1,4),(10,6)]])
    print(json.dumps(out,indent=2))
