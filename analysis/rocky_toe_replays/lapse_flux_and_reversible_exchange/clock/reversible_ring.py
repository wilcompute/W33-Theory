"""Flat gauge-clock ring: minimax packet and reset/stability replay."""
from math import pi
import json
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize_scalar

def setup(s,p,L=64):
    neutral=s+2*p
    N=4*((L+neutral+3)//4)
    assert N%4==0 and N>=L+neutral
    sites=np.arange(p,p+s)
    angles=[0.,2*pi/3,-2*pi/3]
    qs=[(2*pi*np.arange(N)-th)/N for th in angles]
    Q=[np.exp(1j*np.outer(sites,q))/np.sqrt(N) for q in qs]
    A=[]
    for q,F in zip(qs,Q):
        d=abs(np.exp(-1j*N*np.sin(q))-np.exp(-1j*N*q))**2
        A.append(((F*d)@F.conj().T).real)
    assert np.max(abs(A[1]-A[2]))<2e-12
    def mix(a):
        l,f=eigh(a*A[0]+(1-a)*A[1],subset_by_index=[0,0])
        return l[0],f[:,0]
    b=minimize_scalar(lambda a:-mix(a)[0],bounds=(0,1),method="bounded",options={"xatol":3e-15})
    a=max((0.,1.,b.x),key=lambda a:mix(a)[0])
    floor,f=mix(a)
    mx=max(f@B@f for B in A)
    # At a degenerate dual crossing, balance the two quadratic forms
    # within the nearly degenerate ground-state space before selecting f.
    if mx-floor>1e-7:
        e,V=eigh(a*A[0]+(1-a)*A[1])
        G=V[:,(e-e[0])<1e-6]
        l,U=eigh(G.T@(A[0]-A[1])@G)
        if l[0]<=0<=l[-1] and l[-1]>l[0]:
            y=np.sqrt(l[-1]/(l[-1]-l[0]))
            f=G@(y*U[:,0]+np.sqrt(1-y*y)*U[:,-1])
            mx=max(f@B@f for B in A)
    assert mx-floor<1e-7
    if f.sum()<0:f*=-1
    return N,neutral,sites,angles,qs,Q,f,floor,mx

def replay(s,p,L=64):
    N,R,sites,angles,qs,Q,f,floor,mx=setup(s,p,L)
    tests=[]
    for dt in [0,p/4,-p/4,p/2,-p/2,N/2,N] if p else [0,N/2,N]:
        caps=[]; clocks=[]; logical=[]; full=[]
        for th,q,F in zip(angles,qs,Q):
            u=np.fft.ifft(np.exp(-1j*(N+2*dt)*np.sin(q))*(F.conj().T@f),norm='ortho')
            u*=np.exp(-1j*th*np.arange(N)/N)
            caps.append(float(np.linalg.norm(u[:R])**2))
            turns=1+round(dt/(N/2))
            z=f@u[sites]*np.exp(-1j*turns*th)
            clocks.append(float(abs(z)**2))
            logical.append([float(z.real),float(z.imag)])
            full.append(float(np.linalg.norm(u-np.pad(f,(p,N-p-s))*np.exp(1j*turns*th))**2))
        if dt==0:assert abs(max(full)-mx)<1e-12
        tests.append(dict(JT_offset=dt,worst_ready_probability=min(caps),worst_clock_return_probability=min(clocks),
                          demodulated_return_amplitude=logical,worst_full_state_error_sq=max(full)))
    return dict(L=L,packet_width=s,pad_each_side=p,N=N,ready_interval_size=R,JT=N/2,
                minimax_lower_bound_error_sq=floor,minimax_upper_bound_error_sq=mx,
                integer_envelope=[int(round(x*10**9)) for x in f],readout=tests)

if __name__=="__main__":
    rows=[replay(s,p) for s,p in [(4,0),(8,0),(12,0),(16,0),(20,0),(24,0),(32,0),(48,0),(64,0),(16,8),(24,8),(24,16),(32,16),(48,16)]]
    print(json.dumps(rows,indent=2))
