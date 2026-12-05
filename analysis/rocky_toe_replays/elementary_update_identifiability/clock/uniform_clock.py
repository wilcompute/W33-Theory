"""Uniform gauge-history clock: odd-ring proof bounds and exact sine replays."""
from math import pi, sqrt
import json
import numpy as np
from scipy.linalg import svdvals
from scipy.optimize import minimize_scalar

def spline(w):
    f=np.ones(w)
    for _ in range(3):f=np.convolve(f,np.ones(w))
    assert len(f)==4*w-3
    d=np.convolve(f,[1,-3,3,-1])
    assert np.dot(d,d)==20*w
    return f/np.linalg.norm(f),sqrt(20*w)/np.linalg.norm(f)

def flat_plan(L,w,slack=0):
    f,d3=spline(w)
    s=len(f)
    # n odd (L even); simultaneous idle capture across 2*slack+1 integer shifts.
    n=2*s+L-1+2*slack
    assert n%2==1
    assert slack>=0
    m=s+L-1
    x=np.arange(1,n+1)
    q=np.zeros(n,complex)
    q[:s]=f*(-1j)**(x[:s]%4)
    NN=2*(n+1)
    E=2*np.cos(2*pi*np.arange(NN)/NN)
    qext=np.zeros(NN,complex)
    qext[1:n+1]=q
    qext[-n:]=-q[::-1]
    R=np.fft.fft(qext)
    assert abs(np.linalg.norm(qext)**2-2)<1e-12
    checks=[]
    for t in (m,m+slack,m+2*slack) if slack else [m]:
        out=np.fft.ifft(R*np.exp(-1j*E*t/2))[1:n+1]
        target=np.zeros(n,complex)
        target[t:t+s]=f*(-1j)**(x[t:t+s]%4)
        p=np.vdot(out[m:],out[m:]).real
        err=np.linalg.norm(out-target)
        bound=sqrt(2)*t*(pi/2)**3*d3/6
        assert abs(np.linalg.norm(out)-1)<1e-12
        assert err<=bound+1e-12 and 1-p<=err**2+1e-12
        checks.append(dict(JT=t/2,probability=p,state_error=err,rigorous_loss_upper=min(bound**2,1)))
    return dict(L=L,w=w,profile_sites=s,clock_sites=n,slack=slack,checks=checks)

def optimum_capture(L,s):
    # Both lead widths s; the program is still exactly L consecutive kicks.
    n=2*s+L-1
    x=np.arange(1,n+1); k=pi*x/(n+1)
    A=np.sin(np.outer(x[:s],k))*sqrt(2/(n+1))
    B=np.sin(np.outer(x[-s:],k))*sqrt(2/(n+1))
    E=2*np.cos(k)
    def p(t):return float(svdvals((B*np.exp(-1j*E*t))@A.T,check_finite=False)[0]**2)
    # Refine any grid-local peak in the window. This is NOT a certified
    # optimization over continuous time, only exact-in-input SVD at sampled times.
    grid=np.linspace(L/2, (L+3*s)/2,121); samples=[p(t) for t in grid]
    candidates=[(samples[0],grid[0]),(samples[-1],grid[-1])]
    for i in range(1,len(grid)-1):
        if samples[i]>=max(samples[i-1],samples[i+1]):
            r=minimize_scalar(lambda t:-p(t),bounds=(grid[i-1],grid[i+1]),method='bounded')
            candidates.append((-r.fun,r.x))
    probability,t=max(candidates)
    return dict(s=s,n=n,probability=probability,JT=t,earliest_tested_JT=L/2,latest_tested_JT=(L+3*s)/2)

if __name__=='__main__':
    experiments=[flat_plan(64,w) for w in [2,3,4,6,8,12,16,20,24,32,40,48]]
    experiments += [flat_plan(64,12,16),flat_plan(64,24,16)]
    scaling=[flat_plan(L,int(np.ceil(6*L**(1/3)))) for L in [64,512,4096,32768,262144]]
    checks=[optimum_capture(64,s) for s in [1,2,4,6,8,10,12,16,20,24]]
    print(json.dumps(dict(flat_experiments=experiments,scaling=scaling,numerical_lead_svd=checks),indent=2))
