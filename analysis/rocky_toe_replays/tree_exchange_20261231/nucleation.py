"""Reversible one-record replacement with symmetric phase selection."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'exchange_arrow_20261231'))
from feedback import contrast,branches,profile
import numpy as np
from scipy.special import logsumexp
from scipy.integrate import quad
from scipy.optimize import brentq

def f(x):return np.arctanh(contrast(x))
def chain(n,m):
    k=np.arange(m+1);b=2*k/m-1
    h=np.array([np.sign(x)*n*f(abs(x)) for x in b])
    a=(1+np.tanh(h))/2
    up=(1-k/m)*a;dn=k/m*(1-a)
    P=np.diag(1-up-dn)+np.diag(up[:-1],1)+np.diag(dn[1:],-1)
    l=np.r_[0,np.cumsum(np.log(up[:-1])-np.log(dn[1:]))]
    pi=np.exp(l-logsumexp(l))
    C=pi[:,None]*P
    assert np.allclose(C,C.T,atol=1e-12) and np.allclose(pi,pi[::-1])
    # Deterministic reversible realization on cells of volume pi[i].
    def baker(i,u,v):
        j=np.searchsorted(np.cumsum(P[i]),u,side="right")
        return j,(u-P[i,:j].sum())/P[i,j],P[j,:i].sum()+P[j,i]*v
    rng=np.random.default_rng(901)
    for _ in range(128):
        i=rng.integers(m+1)
        u,v=rng.random(2)
        j,a1,a2=baker(i,u,v)
        l,c,d=baker(j,a2,a1)
        assert l==i and np.allclose([d,c],[u,v])
        assert np.isclose(pi[j]*P[j,i]/P[i,j],pi[i],atol=0)
    # Hitting times by conductance of the interval, no dense ill-conditioned inverse.
    lo,hi=branches(n)
    mid=m//2
    j=np.searchsorted(b,lo,side='right')
    w=np.argmin(abs(b-hi))
    plus=np.cumsum(pi);minus=np.cumsum(pi[::-1])[::-1]
    # Absolute magnetization chain reflected at zero.
    t0=sum((pi[mid]+2*pi[mid+1:i+1].sum())/(2*pi[i]*up[i]) for i in range(mid,j))
    t1=sum(minus[i]/(pi[i]*dn[i]) for i in range(j,w+1))
    # Erase old bit and insertion record after observing new bit and all other bits.
    # Stationarity gives P(old=1 | count of other ones j) exactly.
    j0=pi[:-1]*(m-k[:-1])/m;j1=pi[1:]*k[1:]/m
    # New bit is correlated with old bit if the feedback uses the entire register.
    W=np.array([j0*(1-a[:-1]),j1*(1-a[1:]),j0*a[:-1],j1*a[1:]]).reshape(2,2,m)
    entropy=-np.sum(W*np.log(W/W.sum(axis=1,keepdims=True)))
    return [n,m,float(pi[abs(b)>lo].sum()),float(t0),float(t1),float(entropy)]
def test():
    # Limit log stationary density per voter relative to zero.
    def barrier(n):
        b=branches(n)[1]
        return n*quad(f,0,b)[0]-((1+b)*np.log1p(b)+(1-b)*np.log1p(-b))/2
    crit=brentq(barrier,32,48)
    return dict(critical=crit,rows=[chain(n,m) for n in [32,36,40,48] for m in [32,128,512]])
if __name__=='__main__':print(test())
