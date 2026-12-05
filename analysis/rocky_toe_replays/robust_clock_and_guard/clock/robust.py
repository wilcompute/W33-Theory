"""Exact-factor clock controls: disordered arrival and the neutral-port dephasing identity."""
from itertools import product
from math import pi
import numpy as np
from scipy.linalg import expm,solve_continuous_lyapunov,solve_sylvester,eigvals

N=8
P=np.zeros((N,N)); P[-1,-1]=1
base=np.sqrt(np.arange(1,N)*np.arange(N-1,0,-1))/2
def jac(j,v):return np.diag(v)+np.diag(j,1)+np.diag(j,-1)
def amp(H,t):return expm(-1j*H*t)[-1,0]
def moments(H,k):
    A=-1j*H-k*P/2
    assert np.max(eigvals(A).real)<0
    I=np.eye(N); X=solve_continuous_lyapunov(A.conj().T,-I)
    assert np.linalg.norm(A.conj().T@X+X@A+I)<1e-7
    Y=solve_continuous_lyapunov(A.conj().T,-2*X)
    u=expm(A*24)[:,0]
    return X[0,0].real,max(0,Y[0,0].real-X[0,0].real**2)**.5, np.vdot(u,u).real

def perm(h):
    return np.eye(3)[(np.arange(3)-h)%3]
def physical(H,a):
    # Real scalar clock hoppings; verify prefix factor on a reduced 3-frame fiber.
    Z=np.kron(np.diag(np.diag(H)),np.eye(3))
    for t,x in enumerate(a):
        p=perm(x);j=H[t+1,t]
        Z[3*(t+1):3*(t+2),3*t:3*(t+1)]=j*p
        Z[3*t:3*(t+1),3*(t+1):3*(t+2)]=j*p.T
    return Z

def verify(seed=20261205):
    rng=np.random.default_rng(seed)
    k=1.75
    gamerr=0;facerr=0
    for i in range(48):
        j=base*rng.uniform(.8,1.2,N-1); v=rng.uniform(-.4,.4,N);H=jac(j,v)
        a=rng.integers(0,3,N-1);t=rng.uniform(.1,10)
        U=expm(-1j*physical(H,a)*t)
        for u in range(N):
            facerr=max(facerr,np.max(abs(U[3*u:3*u+3,:3]-expm(-1j*H*t)[u,0]*perm(sum(a[:u])))))
        for b,c in product((0.,.6,1.75),repeat=2):
            A=lambda d:-1j*(H+d*P)-k*P/2
            X=solve_sylvester(A(c).conj().T,A(b),-k*P)
            X0=np.eye(N)*k/(k+1j*(b-c))
            gamerr=max(gamerr,np.max(abs(X-X0)))
    assert facerr<1e-12 and gamerr<1e-9
    print('prefix-block factorization residual',facerr)
    print('record-dependent terminal-bias exact channel residual',gamerr)
    print('at |b-c|=k: surviving offdiagonal factor',abs(1/(1+1j)))
    Hs=[jac(base*rng.uniform(.8,1.2,N-1),rng.uniform(-.4,.4,N)) for _ in range(256)]
    def pctl(a):return np.quantile(a,[0,.1,.5,.9,1]).round(7).tolist()
    print('disordered closed successful arrival at t=pi (min q10 med q90 max)',pctl([abs(amp(H,pi))**2 for H in Hs]))
    H0=jac(base,np.zeros(N))
    for k in (.25,.5,1.,1.75,2.5,4.,8.):
        M=np.array([moments(H,k) for H in Hs])
        print('k',k,'clean mean/stdev/S24',np.round(moments(H0,k),6).tolist(),
              'disordered mean-time pct',pctl(M[:,0]),'S(24) pct',pctl(M[:,2]))
if __name__=='__main__':verify()
