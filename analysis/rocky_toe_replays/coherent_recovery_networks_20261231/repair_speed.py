#!/usr/bin/env python3
"""Selective local Gauss recovery: direct lattice and Fourier minimax tests."""
import json
from pathlib import Path
import numpy as np
from math import acosh,ceil,log,cosh
from scipy.special import eval_chebyt

def B(E):return sum(E[i]-np.roll(E[i],1,axis=i) for i in range(3))
def BT(q):return np.stack([q-np.roll(q,-1,axis=i) for i in range(3)])
def lap(q):return B(BT(q))
# Project via scalar FFT; divergence, curl, harmonic all tested independently
def curl(E):
    return np.array([np.roll(E[j],-1,axis=i)-E[j]-(np.roll(E[i],-1,axis=j)-E[i]) for i,j in [(0,1),(0,2),(1,2)]])
def eigen(N):
    l=4*np.sin(np.pi*np.arange(N)/N)**2
    return l[:,None,None]+l[None,:,None]+l[None,None,:]
def proj(E,q):
    N=q.shape[0];lam=eigen(N); f=np.fft.fftn(B(E)-q);f[0,0,0]=0
    lam[0,0,0]=1
    return E-BT(np.fft.ifftn(f/lam).real)

def polynomial_rates(N,eps=1e-3):
    lam=eigen(N).ravel()[1:];lo=float(lam.min());hi=12.
    ratio=(hi+lo)/(hi-lo);p=ceil(acosh(1/eps)/acosh(ratio))
    alpha=2/(hi+lo);q=(hi-lo)/(hi+lo)
    steps=ceil(log(eps)/log(q))
    x=(hi+lo-2*lam)/(hi-lo)
    pmax=float(np.max(abs(np.cos(p*np.arccos(np.clip(x,-1,1)))/cosh(p*acosh(ratio)))))
    assert pmax<=eps*(1+1e-9)
    return dict(N=N,gap=lo,degree=p,stationary_steps=steps,max_residual=pmax,
                slowest_photon_period=2*np.pi/np.sqrt(lo),stationary_first_step=1-alpha*lo)

def direct(N,seed):
    rng=np.random.default_rng(seed);E=rng.normal(size=(3,N,N,N));q=rng.normal(size=(N,N,N));q-=q.mean()
    E0=proj(E,q);s0=B(E)-q
    lo=4*np.sin(np.pi/N)**2;hi=12.
    c=(hi+lo)/(hi-lo);scale=2/(hi-lo)
    r=polynomial_rates(N);p=r['degree']
    # T_j(cI-scale B^TB) normalized by T_j(c), to affine fixed set BE=q.
    # two iterates only; T_0=1. No global inversion in this update.
    old=E.copy()
    new=E-scale/c*BT(s0)
    Cprev=1.;C=c
    for j in range(1,p):
        Cnext=2*c*C-Cprev
        nxt=(2*C/Cnext)*(c*new-scale*BT(B(new)-q))-(Cprev/Cnext)*old
        old,new=new,nxt;Cprev,C=C,Cnext
    # Projection and every transverse Fourier component unchanged.
    rel=np.linalg.norm(B(new)-q)/np.linalg.norm(s0)
    err=np.linalg.norm(new-E0)/np.linalg.norm(E-E0)
    curlerr=np.max(abs(curl(new)-curl(E)))
    harmon=np.max(abs(np.mean(new-E,axis=(1,2,3))))
    assert rel<=r["max_residual"]+1e-11 and err<=r["max_residual"]+1e-11
    assert curlerr<1e-10 and harmon<1e-11
    assert np.max(abs(B(E0)-q))<1e-10
    return dict(**r,relative_gauss_residual=rel,relative_projection_error=err,curl_residual=curlerr,harmonic_change=harmon)

# Explicit finite-speed coherent recovery comparator, skew-adjoint exchange
# dot E= -B^T u, dot u=B E-q (q fixed), conserve norm wrt E0.
# p(k)=cos(sqrt(lambda)t). For N multiple of4, eigenvalues 2 and 4 occur.
# No shared exact recovery time: sqrt(2)/2 irrational, both cosine zeros impossible.
rates=[polynomial_rates(N) for N in [8,16,32,64,128,256]]
direct_tests=[direct(N,N+1) for N in [4,8,12,16,24,32]]
# At t for full first-mode transfer, measure worst remaining syndrome, and energy.
wave=[]
for N in [8,16,32,64]:
    lam=eigen(N).ravel()[1:];lo=lam.min();t=np.pi/(2*np.sqrt(lo))
    cos=np.cos(np.sqrt(lam)*t);sin=np.sin(np.sqrt(lam)*t)
    assert np.max(abs(cos*cos+sin*sin-1))<1e-14
    gamma=2*np.sqrt(lo)
    # hyperbolic cleaning amplitude real: critical slow mode exp(-γt/2)(1+γt/2)
    # maximum over λ≥lo bounded by exp(-x)(1+x) using |sin y|/y<=1
    x=10.;tau=x/np.sqrt(lo);w=np.sqrt(np.maximum(lam-lo,0));a=np.exp(-x)*(np.cos(w*tau)+x*np.sinc(w*tau/np.pi))
    assert np.max(abs(a))<=np.exp(-x)*(1+x)+1e-12
    wave.append(dict(N=N,one_mode_swap_time=t,worst_remaining_amplitude=float(np.max(abs(cos))),energy_residual=float(np.max(abs(cos*cos+sin*sin-1))),damped_time=tau,damped_bound=float(np.exp(-x)*(1+x)),damped_worst=float(np.max(abs(a)))))
out=dict(rates=rates,direct=direct_tests,wave=wave)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
