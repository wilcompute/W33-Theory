"""Polarized diagonal torus ADM bracket. Include terms through degree four."""
import json
from pathlib import Path
import numpy as np

def run(n,scheme):
    x=2*np.pi*np.arange(n)/n
    def D(f):
        if scheme=='spectral':
            return np.fft.ifft(1j*np.fft.fftfreq(n,1/n)*np.fft.fft(f)).real
        return (np.roll(f,-1,axis=-1)-np.roll(f,1,axis=-1))*n/(4*np.pi)
    q=np.array([np.cos(x)+.1*np.sin(2*x),.4*np.cos(2*x),-.2*np.sin(x)])
    p=np.array([np.sin(2*x)+.2*np.cos(x),np.sin(x),.4*np.cos(2*x)])
    N=1+.3*np.cos(x)
    M=np.cos(2*x)+.2*np.sin(x)
    def grad(t,lapse,order):
        a,b,c=t*q
        P=t*p
        A,B,C=D(t*q)
        v=a+b+c
        f=v-2*a
        T=(P*P).sum(0)/4-P.sum(0)**2/8
        def ex(h,m):
            if order is None:return np.exp(h)
            z=np.ones_like(h)
            for j in range(m,0,-1):z=1+z*h/j
            return z
        k=15 if order is None else order
        dp=lapse*ex(-v,k-2)*(P/2-P.sum(0)/4)
        dq=np.zeros_like(dp)
        if k>=3:dq-=lapse*T*ex(-v,k-3)
        # terms 2 exp(f) [D^2(b+c) + B^2+C^2+BC-A(B+C)]
        U=D(B+C)
        V=B*B+C*C+B*C-A*(B+C)
        Z=2*lapse*(U*ex(f,k-2)+(V*ex(f,k-3) if k>=3 else 0))
        dq+=np.stack([-Z,Z,Z])
        dq-=D(2*lapse*ex(f,k-2)*np.array([-B-C,2*B+C-A,2*C+B-A]))
        dq[1:]+=D(D(2*lapse*ex(f,k-1)))
        return dq,dp
    def test(t,order):
        a,b=grad(t,N,order)
        c,d=grad(t,M,order)
        lhs=np.sum(a*d-b*c)/n
        rhs=np.mean(np.exp(-2*t*q[0])*(N*D(M)-M*D(N))*(t*t*np.sum(p*D(q),0)-t*D(p[0])))
        return float(lhs-rhs)
    ts=[.1,.05,.025,.0125]
    return {str(k):[test(t,k) for t in ts] for k in [2,3,4,None]}
if __name__=='__main__':
    data={str(n):{typ:run(n,typ) for typ in ['central','spectral']} for n in [17,33,65,129]}
    print(data['65'])
    assert max(map(abs,data['65']['spectral']['None']))<1e-12
    for k in [2,3,4]:
        a=data['65']['spectral'][str(k)]
        assert abs(a[-2]/a[-1])>2**(k-.35)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
