"""Autonomous marked carrier clock, exact gauge covariance and reciprocal null test."""
import numpy as np
from scipy.linalg import eigh
from itertools import product
from math import sqrt,pi
P=3

def permute(action):
    return np.array([np.ravel_multi_index(action(m,r,b),(3,)*3)
                     for m,r,b in product(range(3),repeat=3)])
def hop(a):
    return permute(lambda m,r,b:((m+a)%3,r,b))
def port():
    return permute(lambda m,r,b:((r-b)%3,r,(b+m-r)%3))
def local_gauge(place,root):
    return permute(lambda m,r,b:((m+place)%3,(r+root)%3,b))
def clock(a):
    N=len(a)+1
    M=np.zeros((27*(N+1),)*2)
    U=[hop(x) for x in a]+[port()]
    ix=np.arange(27)
    for t,p in enumerate(U):
        i=t*27+ix; j=(t+1)*27+p
        M[j,i]=M[i,j]=.5*sqrt((t+1)*(N-t))
    return M
def run(H,b):
    N=H.shape[0]//27-1
    q=np.zeros(H.shape[0],complex)
    for r in range(3):
        q[np.ravel_multi_index((r,r,b),(3,)*3)]=1/sqrt(3)
    ev,U=eigh(H)
    q1=U@(np.exp(-1j*pi*ev)*(U.conj().T@q))
    q2=U@(np.exp(-2j*pi*ev)*(U.conj().T@q))
    return q,q1,q2
def reciprocal(a,g,v):
    H=np.diag(v).astype(complex)
    for i in range(len(a)):
        j=(i+1)%len(a);link=g[i]*np.exp(2j*pi*a[i]/3)
        H[j,i]=link;H[i,j]=link.conjugate()
    return H
def diagevolution(H,t):
    ev,U=eigh(H)
    return np.exp(-1j*t*ev)@abs(U[0])**2

def main():
    rng=np.random.default_rng(501); worst=0.; rec=0.
    for j in range(24):
        a=rng.integers(0,3,6)
        w=int(a.sum()%3);H=clock(a);N=7
        for b in range(3):
            q,q1,q2=run(H,b)
            ideal=np.zeros_like(q)
            for r in range(3):
                i=N*27+np.ravel_multi_index(((r-b)%3,r,(b+w)%3),(3,)*3)
                ideal[i]=(-1j)**N/sqrt(3)
            worst=max(worst,max(abs(q1-ideal)),max(abs(q2-(-1)**N*q)))
        lam=rng.integers(0,3,6)
        ap=(a+np.roll(lam,-1)-lam)%3
        place=list(lam)+[lam[0],lam[0]]
        p=np.concatenate([t*27+local_gauge(h,lam[0]) for t,h in enumerate(place)])
        assert np.array_equal(clock(ap)[np.ix_(p,p)],H)
        g=rng.uniform(.1,2,6); v=rng.uniform(-1,1,6)
        He=reciprocal(a,g,v); Hm=reciprocal(-a,g,v)
        assert np.array_equal(He.T,Hm)
        for t in (0.,.1,.3,1.,5.,20.):
            rec=max(rec,abs(diagevolution(He,t)-diagevolution(Hm,t)))
    print('all three record symbols, marked exact-transfer and reverse max residual',worst)
    print('nonuniform reciprocal ring +/- flux return amplitude equality residual',rec)
    assert worst<1e-12 and rec<1e-12

    # Cyclotomic support of a rational sequence on the combined 18-sample twist grid.
    import math
    units=[a for a in range(18) if math.gcd(a,18)==1]
    small={k for k in range(18) if min(k,18-k)<=5}
    allowed=[j for j in sorted(small) if {(j*u)%18 for u in units}<=small]
    assert allowed==[0,3,15]
    # Any integer sequence with these Fourier modes has n+2 - n+1 + n = constant.
    # Integer sequence with residues (-n mod 3) violates that identity.
    target=np.array([(-n)%3 for n in range(18)])
    disp=(np.roll(target,-2)-np.roll(target,-1)+target)%3
    assert len(set(disp))==3
    print('R<=5 rational Fourier modes',allowed,'target recurrence residues',disp.tolist())
    angle=2*pi*np.arange(18)/18
    b=-2*np.sin(6*angle)/(3*sqrt(3))
    assert np.max(abs(np.exp(-2j*pi*b)-np.exp(2j*pi*np.arange(18)/3)))<1e-13

if __name__=='__main__':main()
