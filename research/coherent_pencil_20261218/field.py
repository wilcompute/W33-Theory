"""Periodic TT field with a bounded, derivative-only cubic and quartic interaction."""
import numpy as np,json
from tensor_clock import symbol
def simulate(n=9):
    k=symbol(2*np.pi*np.fft.fftfreq(n))
    p=np.stack(np.meshgrid(k,k,k,indexing='ij'),-1)
    p2=(p*p).sum(-1)[...,None,None]
    P=np.eye(3)-p[...,None]*p[...,None,:]/np.where(p2==0,1,p2)
    P[0,0,0]=0
    J=np.cross(p[...,None,:],np.eye(3)).swapaxes(-1,-2)
    def fft(x):return np.fft.fftn(x,axes=(0,1,2),norm='ortho')
    def inv(x):return np.fft.ifftn(x,axes=(0,1,2),norm='ortho').real
    def tr(x):return np.trace(x,axis1=-2,axis2=-1)[...,None,None]
    def C(x):
        D=-J@fft(x)@J
        return inv(.5j*(J@D-D@J))
    def initial(seed):
        A=fft(np.random.default_rng(seed).normal(size=J.shape))
        A=P@((A+A.swapaxes(-1,-2))/2)@P
        return .05*inv(A-tr(A)*P/2)
    h=initial(2);v=initial(3)
    g=.08;u=.02
    def energy(h,v):
        y=C(h)
        return .5*((v*v).sum()+(p2*abs(fft(h))**2).sum())+(g*tr(y@y@y)/3+u*tr(y@y)**2/4).sum()
    def force(h):
        y=C(h)
        return -inv(p2*fft(h))-C(g*(y@y)+u*tr(y@y)*y)
    delta=1e-6
    assert abs((energy(h+delta*v,v)-energy(h-delta*v,v))/(2*delta)+(force(h)*v).sum())<1e-7
    def integrate(dt,N):
        x=h.copy();w=v.copy();a=force(x);e=energy(x,w);err=0
        for i in range(N):
            w+=a*(dt/2)
            x+=dt*w
            a=force(x)
            w+=a*(dt/2)
            err=max(err,abs(energy(x,w)/e-1))
        t=dt*N
        f=np.sqrt(p2)
        free=inv(np.cos(f*t)*fft(h)+t*np.sinc(f*t/np.pi)*fft(v))
        return dict(dt=dt,steps=N,energy_drift=err,divergence=np.max(abs(fft(x)@p[...,None])),
                 trace=np.max(abs(tr(x))),relative_to_free=np.linalg.norm(x-free)/np.linalg.norm(free))
    out=[integrate(.02,100),integrate(.01,200)]
    assert out[-1]['trace']<1e-10 and out[-1]['divergence']<1e-10
    assert out[-1]['energy_drift']<.3*out[0]['energy_drift']
    return out
if __name__=='__main__':print(json.dumps(simulate(),indent=2))
