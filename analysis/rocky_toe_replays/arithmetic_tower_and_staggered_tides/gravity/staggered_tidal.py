"""Retarded lattice linearized Einstein response to a conserved compact stress pulse."""
import numpy as np
from math import comb
import sys
from numpy.polynomial import Polynomial
from scipy.special import roots_legendre

RADIUS=.080
DURATION=.205
X=(1/9,3/9,0.)
TIMES=(.05,.10,.16,.195,.212,.23,.24,.27,.32,.385,.46)
g=Polynomial([0,1])**5*Polynomial([1,-1])**5*1024
g2=g.deriv(2)
def pulse(t,d=0):
    z=np.asarray(t)/DURATION
    return np.where((z>0)&(z<1),(g2(z)/DURATION**2 if d else g(z)),0.)
def momentum(f,n,order):
    z=np.sin(np.pi*f)
    coeff=[comb(2*k,k)/(4**k*(2*k+1)) for k in range(order)]
    return 2*n*z*np.polynomial.polynomial.polyval(z*z,coeff)

def setup(n,order):
    f=np.fft.fftfreq(n)
    x,y,z=np.ix_(f,f,f)
    zed=(x*x+y*y+z*z)/RADIUS**2
    F=np.zeros_like(zed)
    F[zed<1]=np.exp(1-1/(1-zed[zed<1]))
    F/=F.sum()
    K=np.fft.fftn(F).real
    wave=np.exp(2j*np.pi*n*(X[0]*x+X[1]*y+X[2]*z)).real*K
    p=momentum(f,n,order)
    px,py,pz=np.ix_(p,p,p)
    s=px*px+py*py+pz*pz
    a=py*py-pz*pz
    pr=np.zeros_like(s)
    np.divide(a*(s+px*px),2*s*s,out=pr,where=s>0)
    # After switch-off the TT and full expressions have exactly the same kernel.
    W=-a*(s+px*px)/4
    np.testing.assert_allclose(W,-s*s*pr/2,rtol=1e-14,atol=1e-14)
    # scalar projector divided symbol has no relation to an FFT output choice at p=0
    return wave,s,a,pr,W
def run(n,order,nquad):
    wave,s,a,pr,W=setup(n,order)
    v=np.sqrt(s); u,p=roots_legendre(nquad)
    out=[]
    for t in TIMES:
        end=min(t,DURATION)
        ts=(u+1)*end/2
        Q=np.zeros_like(s)
        for b,c in zip(t-ts,p*pulse(ts)*end/2):
            Q+=c*b*np.sinc(v*b/np.pi)
        # General formula specialized to F11=F1i=0.
        # Remaining h00 contribution: -p1^2 a Q/4. Using common dispersive numerator:
        full=W*Q + a*pulse(t)/4
        tt=W*Q-.5*pr*(pulse(t,2)-s*pulse(t))
        out.append((np.sum(wave*full),np.sum(wave*tt)))
    return np.array(out)

if __name__=="__main__":
    print("probe",X,"radius",RADIUS,"separation",np.linalg.norm(X)-RADIUS)
    orders=list(map(int,sys.argv[1:])) if len(sys.argv)>1 else [1]
    for order in orders:
      for n in ([27,45,63,81,99] if order==1 else [45,63,81]):
        r=run(n,order,60)
        if n==45:
            np.testing.assert_allclose(r,run(n,order,48),rtol=1e-9,atol=1e-8)
        print(f"n={n} stencil_order={2*order}")
        for t,(f,h) in zip(TIMES,r): print(f"{t:.3f} {f:+.10e} {h:+.10e}",flush=True)
