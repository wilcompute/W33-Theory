import numpy as np
from math import pi
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1]).astype(complex)
I=np.eye(2)
theta=.12
def rot(M,t):
    return np.cos(t)*I+1j*np.sin(t)*M
def run(flux,steps,N=48,Nz=8,trivial=False, direction=1):
    """Only the exactly invariant transverse zero-Landau sector."""
    if not flux: return np.zeros(2),0.,0.,0.
    s=np.sign(flux)
    a=s*Z; b=X; aw=Y
    P=(I-1j*aw@b)/2
    m=np.full(N,.5)
    if not trivial: m[:N//2]=-.5
    R=np.array([rot(b,-theta*(v+2)/2) for v in m])
    p0=2*pi*(np.arange(Nz)+.5-Nz//2)/Nz
    def fac(p):
        return rot(np.cos(p)[:,None,None]*b-np.sin(p)[:,None,None]*a,theta/2)[:,None]
    mask=(np.arange(N)>=N//4)&(np.arange(N)<3*N//4)
    transport=0.
    def shift(F,d,count):
        nonlocal transport
        G=P@F
        if count:
            norm=np.sum(abs(G)**2,axis=(0,2,3))
            transport+=np.dot(norm,np.roll(mask,-d).astype(int)-mask.astype(int))
        return np.roll(G,d,axis=1)+(I-P)@F
    def step(F,p,count=False):
        A=fac(p)
        F=A@(R@F)
        F=shift(F,-1,count)
        F=rot(b,theta)@F
        F=shift(F,1,count)
        return R@(A@F)
    dim=2*N
    e=np.broadcast_to(np.eye(dim).reshape(N,2,dim),(Nz,N,2,dim))
    U=step(e,p0).reshape(Nz,dim,dim)
    K=(U.conj().swapaxes(-1,-2)-U)/(2j*theta)
    En,V=np.linalg.eigh(K)
    assert np.all(En[:,N-1]<0) and np.all(En[:,N]>0)
    F=V[:,:,:N].reshape(Nz,N,2,N)
    particle=lambda f: np.sum(abs(f)**2,axis=(0,2,3))
    initial=particle(F)
    midU=step(e,np.zeros(Nz)).reshape(Nz,dim,dim)[0]
    midE=np.sort(abs(np.linalg.eigvalsh((midU.conj().T-midU)/(2j*theta))))
    for tick in range(steps):
        s0=(tick+.5)/steps
        u=s0-np.sin(2*pi*s0)/(2*pi)
        F=step(F,p0+direction*2*pi*u/Nz,True)
    diff=abs(flux)*(particle(F)-initial)
    turn=abs(flux)*np.sum(abs(np.linalg.svd(np.roll(V[:,:,:N],-direction,axis=0).conj().swapaxes(-1,-2)@F.reshape(Nz,dim,N),compute_uv=False)**2-1))
    mask=(np.arange(N)>=N//4)&(np.arange(N)<3*N//4)
    assert abs(diff[mask].sum()-abs(flux)*transport)<1e-8
    return np.array([diff[mask].sum(),diff[~mask].sum()]),turn,midE[0],midE[2]
if __name__=='__main__':
    for n,t,q,b in [(24,512,1,False),(48,128,1,False),(48,512,1,False),(48,1024,1,False),(48,512,-1,False),(48,512,2,False),(48,512,1,True)]:
        result=run(q,t,n,trivial=b)
        d,pair,wgap,bulk=result
        assert abs(d.sum())<1e-9
        print(n,t,q,b,d.tolist(),pair,wgap,bulk,flush=True)
        if n==48 and t==512 and not b:
            assert abs(abs(d[0])-abs(q))<.02 and abs(pair-abs(q))<.02
        if b: assert abs(d[0])<1e-8 and pair<.01
    d,*_=run(1,512,48,direction=-1)
    print('reverse longitudinal flux',d.tolist(),flush=True)
    assert abs(d[0]+1)<.02
