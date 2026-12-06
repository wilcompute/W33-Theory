import numpy as np, sys
from math import pi
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1,-1]).astype(complex)
I=np.eye(2); I4=np.eye(4)
ax=[np.kron(Z,s) for s in (X,Y,Z)]+[np.kron(Y,I)]
b=np.kron(X,I)
P=[(I4-1j*a@b)/2 for a in ax]
theta=.12
def rot(a,t):return np.cos(t)*np.eye(len(a))+1j*np.sin(t)*a
def run(nx=6,ny=1,nz=4,nw=16,steps=192,flux=1,direction=1,trivial=False):
    # Exact Fourier reduction only in y,z. No occupied band projection in x,w.
    qy=2*pi*np.arange(ny)/ny
    qz=2*pi*(np.arange(nz)+.5-nz//2)/nz
    B=2*pi*flux/nx
    D=4*nx*nw
    m=np.where((np.arange(nw)<nw//2)&(not trivial),-1.,.5)
    R=np.array([rot(b,-theta*(v+4)/2) for v in m])[None,None,None]
    d=np.arange(nw); mask=(d>=nw//4)&(d<3*nw//4)
    current=0.
    rhsw=rot(b,theta); rhsx=rot(b,theta/2)
    def s(F,j,sign,count=False):
        g=P[j]@F
        axis={0:2,3:3}[j]
        if j==3 and count:
            current_local=np.sum(abs(g)**2,axis=(0,1,2,4,5))
            nonlocal current
            current+=np.dot(current_local,np.roll(mask,-sign).astype(int)-mask.astype(int))
        return np.roll(g,sign,axis=axis)+F-g
    def dense(j,p):
        a=np.cos(p)[...,None,None]*b-np.sin(p)[...,None,None]*ax[j]
        return np.cos(theta/2)*I4+1j*np.sin(theta/2)*a
    Ay=dense(1,qy[:,None]-B*np.arange(nx)[None,:])[None,:,:,None]
    def step(F,p,count=False):
        Az=dense(2,p)[:,None,None,None]
        F=s(rhsx@s(R@F,0,-1),0,1)
        F=Az@(Ay@F)
        F=s(rhsw@s(F,3,-1,count),3,1,count)
        F=Ay@(Az@F)
        return R@s(rhsx@s(F,0,-1),0,1)
    eye=np.broadcast_to(np.eye(D).reshape(nx,nw,4,D),(nz,ny,nx,nw,4,D))
    U=step(eye,qz).reshape(nz,ny,D,D)
    assert np.max(abs(U@U.conj().swapaxes(-1,-2)-np.eye(D)))<1e-12
    K=(U.conj().swapaxes(-1,-2)-U)/(2j*theta)
    vals,V=np.linalg.eigh(K)
    assert np.all(vals[:,:,D//2-1]<0) and np.all(vals[:,:,D//2]>0)
    F=V[:,:,:,:D//2].copy().reshape(nz,ny,nx,nw,4,D//2)
    occupation=lambda f:np.sum(abs(f)**2,axis=(0,1,2,4,5))
    init=occupation(F)
    U0=step(eye,np.zeros(nz)).reshape(nz,ny,D,D)[0]
    sv=np.sort(abs(np.linalg.eigvalsh((U0.conj().swapaxes(-1,-2)-U0)/(2j*theta))),axis=1)
    print('gaps',nx,ny,nw,flux,trivial, np.min(abs(vals)),sv[:,:4].tolist(),flush=True)
    for i in range(steps):
        x=(i+.5)/steps
        x-=np.sin(2*pi*x)/(2*pi)
        F=step(F,qz+direction*2*pi/nz*x,True)
    change=occupation(F)-init
    Q=change[mask].sum()
    target=np.roll(V[:,:,:,:D//2],-direction,axis=0)
    overlap=target.conj().swapaxes(-1,-2)@F.reshape(nz,ny,D,D//2)
    excited=D//2*nz*ny-np.sum(abs(overlap)**2)
    assert abs(Q-current)<1e-8 and abs(change.sum())<1e-8
    print('transfer',Q,change[~mask].sum(),'excited',excited,'current',current,flush=True)
    return Q,excited
if __name__=='__main__':
    run(*map(int,sys.argv[1:]))

