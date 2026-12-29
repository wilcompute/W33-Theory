"""Three dimensional periodic ADM probes by complex directional differentiation."""
import numpy as np
import json
from numpy import einsum as e

def experiment(n):
    h=2*np.pi/n
    x,y,z=np.indices((n,n,n))*h
    s,c=np.sin,np.cos
    def d(F,i): return (np.roll(F,-1,i)-np.roll(F,1,i))/(2*h)
    def grad(F): return np.stack([d(F,i) for i in range(3)],-1)
    def v(a,b,c): return np.stack([a,b,c],axis=-1)
    def sym(a,b,c,d,e,f): return v(v(a,b,c),v(b,d,e),v(c,e,f))
    q=sym(1+.12*c(y),.07*s(x+z),.1*c(y+z),1+.2*c(x),.08*s(y),1+.1*s(x-y))
    p=sym(.4*c(x),.3*s(y-z),.2*c(z),.4*s(x),.2*c(y),-.1*c(x+z))
    N=1+.23*s(x)+.1*c(z)
    M=.3*c(y)+.2*s(x-y)+.6*c(x)+.2*s(z)
    X=v(c(x),s(x+y),c(z+y))
    Y=v(s(x+y),s(x),c(x-z))
    def adv(A,B): return sum(A[...,i].reshape(A.shape[:3]+(1,)*(B.ndim-3))*d(B,i) for i in range(3))
    def lie(A,g=q):
        V=e('...ik,...kj->...ij',g,grad(A))
        return adv(A,g)+V+V.swapaxes(-1,-2)
    def dual(A):
        V=grad(A)@p
        return adv(A,p)+p*np.trace(grad(A),axis1=-2,axis2=-1)[...,None,None]-V-V.swapaxes(-1,-2)
    def D(A):return np.mean(np.sum(p*lie(A),axis=(-1,-2)))
    def R(g):
        I=np.linalg.inv(g)
        t=grad(g)
        G=.5*e('...il,...ljk->...ijk',I,t+t.swapaxes(-1,-2)-np.moveaxis(t,-1,-3))
        trace=e('...iik->...k',G)
        Ric=sum(d(G[...,i,:,:],i) for i in range(3))-grad(trace)
        Ric+=e('...k,...kij->...ij',trace,G)-e('...kil,...ljk->...ij',G,G)
        return e('...ij,...ij->...',I,Ric)
    def T(g,P,lam):
        B=P@g
        return (e('...ij,...ji->...',B,B)-lam*e('...ii->...',B)**2)/np.linalg.det(g)
    def H(g,P,L,lam=.5,tweak=0):
        u=T(g,P,lam)
        return np.mean(L*np.sqrt(np.linalg.det(g))*(u+tweak*u*u-R(g)+.1))
    tiny=1.e-22
    def HH(lam=.5,tweak=0):
        tr=e('...ij,...ij->...',q,p)
        F=(2*(1+2*tweak*T(q,p,lam))/np.sqrt(np.linalg.det(q)))[...,None,None]
        vel=F*(q@p@q-lam*q*tr[...,None,None])
        def dq(L,K): return H(q+1j*tiny*K[...,None,None]*vel,p,L,lam,tweak).imag/tiny
        return dq(N,M)-dq(M,N)
    W=e('...ij,...j->...i',np.linalg.inv(q),N[...,None]*grad(M)-M[...,None]*grad(N))
    dd=np.mean(np.sum(dual(Y)*lie(X)+p*lie(X,lie(Y)),axis=(-1,-2)))
    dh=-H(q+1j*tiny*lie(X),p+1j*tiny*dual(X),N).imag/tiny
    ref=D(W)
    return dict(n=n,DD=dd-D(adv(X,Y)-adv(Y,X)),DH=dh-H(q,p,adv(X,N)),
                HH=HH()-ref,reference=ref,wrong_trace=HH(.4)-ref,quadratic=HH(.5,.3)-ref)
if __name__=='__main__':
    rows=[experiment(n) for n in (8,16,32)]
    print(json.dumps(rows,indent=2))
