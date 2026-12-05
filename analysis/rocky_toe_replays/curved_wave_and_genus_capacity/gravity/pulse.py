"""Conserved compact TT superpotential on spatially staggered flat-slicing dS."""
import numpy as np
from numpy.polynomial.legendre import leggauss
import argparse
R=.11
START=-1.4; END=-1.2
TIMES=(-1.195,-1.17,-1.12,-1.06,-1.00,-.94,-.88)
def pulse(N,order):
    x=(np.arange(N)+N//2)%N-N//2; x=x/N
    r2=(x[:,None,None]**2+x[None,:,None]**2+x[None,None,:]**2)/R**2
    f=np.zeros_like(r2); m=r2<1; f[m]=(1-r2[m])**8; f*=N**3/f.sum()
    ff=np.fft.fftn(f)
    k=2*np.pi*np.fft.fftfreq(N,d=1/N); u=np.sin(k/(2*N))
    p=(k if order==0 else (2*N*u if order==1 else 2*N*(u+u**3/6+3*u**5/40)))
    X,Y,Z=(v*v for v in [p[:,None,None],p[None,:,None],p[None,None,:]])
    s=X+Y+Z; w=np.sqrt(s)
    # [(s I-pp) F (s I-pp) - (s I-pp) tr((s I-pp)F)/2]_11
    # F = diag(0,1,-1). Both symmetry-related modes are handled by staggered phases;
    # the diagonal source/readout sits on the ordinary site grid.
    W=(Y-Z)*(s+X)/2
    src,weights=leggauss(80); st=START+(END-START)*(src+1)/2
    strength=weights*(1-src*src)**8; strength/=sum(strength)
    idx=(N//9,N//3,0)
    c=np.zeros_like(s); d=np.zeros_like(s)
    for t0,fac in zip(st,strength):
        u=w*t0
        c+=fac*(w*np.cos(u)/t0-np.sin(u)/t0**2)
        d+=fac*(-w*np.sin(u)/t0-np.cos(u)/t0**2)
    out=[]
    for t in TIMES:
        ew=t**3/2*(c*np.sin(w*t)+d*np.cos(w*t))
        out.append((t,float(np.fft.ifftn(ff*W*ew)[idx].real)))
    return out
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('spec',nargs='+',help='N:order, 0=spectral')
    for cfg in a.parse_args().spec:
        N,o=map(int,cfg.split(':')); print(N,o,pulse(N,o),flush=True)
