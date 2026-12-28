"""Shoot a one-dimensional exchange recurrence, with a terminal cost only."""
import math
import json
import numpy as np
from scipy.optimize import brentq


def chain(x,n,R=80.,H=2.,power=1,profile=False):
    w,m,p,logS=x,H/2,0.,0.
    r=H
    factor=(R/H)**(1/n)
    history=[]
    for i in range(n):
        h=r*(factor-1)
        t=r+h/2
        def step(d):
            u=w+d/2
            V=h*(1-u*u)**2/(2*t*t)
            K=d*d/h
            F=h*u*(u*u-1)/(t*t)
            N=1-2*(m+V/2)/t
            if power==1:
                E=math.exp(-2*K/t)
                slope=E
            else:
                E=1/(1+2*K/t)
                slope=E**2
            return (E*p+(1+E)*F/2)*h/(2*N*slope),V,F,E
        d=0.
        for j in range(60):
            a,V,F,E=step(d)
            if abs(a-d)<1.e-14: break
            d=a
        else: raise ArithmeticError('edge did not converge')
        if profile: history.append((r,w,m,logS,p))
        p=E*p+(1+E)*F
        m+=(t/2-m-V/2)*(1-E)+V
        logS+=math.log(E)
        w+=d
        r*=factor
        if abs(w)>2: break
    if profile: history.append((r,w,m,logS,p))
    return w+1+r*p/2,m,math.exp(logS),history


def cost(w,r,power):
    h=np.diff(r)
    t=r[:-1]+h/2
    V=h*(1-((w[1:]+w[:-1])/2)**2)**2/(2*t*t)
    a=2*np.diff(w)**2/(h*t)
    E=np.exp(-a) if power==1 else 1/(1+a)
    m=r[0]/2
    for z,v,e in zip(t,V,E):
        m+=(z/2-m-v/2)*(1-e)+v
    return m+(w[-1]+1)**2/r[-1]


def second(w,r,power):
    """Exact directional recurrence along w -> w + epsilon (w+1)."""
    m,d,dd=r[0]/2,0.,0.
    for left,right,x,y in zip(w,w[1:],r,r[1:]):
        t,h,u=(x+y)/2,y-x,(left+right)/2
        a=2*(right-left)**2/(t*h)
        E=math.exp(-a) if power==1 else 1/(1+a)
        Ep=-2*a*(E if power==1 else E**2)
        Epp=E*(4*a*a-2*a) if power==1 else 8*a*a*E**3-2*a*E**2
        V=h*(1-u*u)**2/(2*t*t)
        vp=2*h*u*(u*u-1)*(1+u)/t**2
        vpp=2*h*(3*u*u-1)*(1+u)**2/t**2
        b=m+V/2-t/2
        dd=E*dd+2*Ep*(d+vp/2)+Epp*b+(1+E)*vpp/2
        d=E*d+Ep*b+(1+E)*vp/2
        m+=(t/2-m-V/2)*(1-E)+V
    return dd+2*(w[-1]+1)**2/r[-1]


def test(n,power,R=80.):
    x=brentq(lambda x:chain(x,n,R,power=power)[0],.32,.36,xtol=1e-14)
    res,m,S,history=chain(x,n,R,power=power,profile=True)
    r,w,ms,l,p=np.array(history).T
    assert len(w)==n+1 and abs(res)<1e-8
    rng=np.random.default_rng(5)
    v=rng.normal(size=n+1)
    deriv=cost(w+1e-16j*v,r,power).imag/1e-16
    assert abs(deriv)<1e-8
    # Curvature of terminal objective in amplitude direction, not Lorentzian stability.
    z=w+1
    e=1e-3
    approx=(cost(w+e*z,r,power)+cost(w-e*z,r,power)-2*cost(w,r,power))/e**2
    curv=second(w,r,power)
    assert curv<0 and abs(approx-curv)<1e-4
    return dict(n=n,power=power,R=R,w_h=x,m_R=m,S_h=S,derivative=deriv,
                amplitude_curvature=curv,nodes=int(sum(w[1:]*w[:-1]<0)))

if __name__=='__main__':
    rows=[test(n,p) for p in (1,2) for n in (64,128,256,512,1024,2048)]
    rows.extend(test(n,p,640) for p in (1,2) for n in (512,2048,8192))
    assert max(abs(r["derivative"]) for r in rows)<1e-8 and all(r["nodes"]==1 for r in rows)
    print(json.dumps(rows,indent=2))
