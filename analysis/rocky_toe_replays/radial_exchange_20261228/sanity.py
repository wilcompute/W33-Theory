"""Complex-step test of the local Hamiltonian gradients with mobile momentum."""
import numpy as np
import json
def cost(w,p,h):
    t=(np.arange(len(w)-1)+.5)*h
    J=np.diff(w)**2/h+.5*h*(p[1:]**2+p[:-1]**2)
    u=(w[:-1]+w[1:])/2
    V=h*(1-u*u)**2/(2*t*t)
    E=np.exp(-2*J/t)
    m=0
    for r,e,v in zip(t,E,V):
        m+=(r/2-m-v/2)*(1-e)+v
    return m

def test(n):
    h=12/n
    x=np.linspace(0,12,n+1)
    w=1-.4*np.exp(-(x-6)**2)
    p=np.sin(x)*np.exp(-(x-6)**2)
    m=0
    entries=[]
    for i in range(n):
        u=(w[i]+w[i+1])/2
        C=(i+.5)*h/2
        J=(w[i+1]-w[i])**2/h+h*.5*(p[i]**2+p[i+1]**2)
        V=h*(1-u*u)**2/(8*C*C)
        E=np.exp(-J/C)
        D=(1-(m+.5*V)/C)*E
        B=(1+E)*.5*h*u*(u*u-1)/(4*C*C)
        m+=(C-m-.5*V)*(1-E)+V
        entries.append((D,B,E))
    S=1.
    dw=np.zeros_like(w)
    dp=np.zeros_like(w)
    for i in range(n-1,-1,-1):
        D,B,E=entries[i]
        q=2*D*(w[i+1]-w[i])/h
        dw[i:i+2]+=S*D*p[i:i+2]/2
        dp[i:i+2]+=S*np.array([q-B,-q-B])/(2*h)
        S*=E
    a,b=np.random.default_rng(n).normal(size=(2,n+1))
    actual=cost(w+1j*1e-16*a,p+1j*1e-16*b,h).imag/1e-16
    err=abs(actual-2*h*(dw@b-dp@a))
    assert err<1e-10
    return float(err)
print(json.dumps([test(n) for n in (32,64,128,256)]))
