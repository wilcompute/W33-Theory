"""Gaussian and exact low-order comparison of a local quartic dart term."""
import numpy as np
from fractions import Fraction as Q
from math import comb

def block(l,w,e):
    U=np.zeros((l,l),dtype=complex)
    for i in range(l):U[(i+1)%l,i]=1
    U[0,-1]=np.exp(2j*np.pi*w/3)
    K=np.eye(l)-e*(U+U.conj().T)
    k,V=np.linalg.eigh(K)
    C=(V/np.sqrt(k))@V.conj().T # <z_i z_j^*> for z=x+iy with two real coordinates
    a=C.diagonal().real
    var=np.sum(16*a[:,None]*a[None,:]*abs(C)**2+4*abs(C)**4)
    return np.sqrt(k).sum(),a.mean()/2,2*np.sum(a*a),var

def compare(e):
    z,p,n,g=[block(l,w,e) for l,w in [(6,0),(6,1),(6,-1),(18,0)]]
    assert np.isclose(g[0],z[0]+p[0]+n[0],rtol=0,atol=6e-14)
    assert np.isclose(g[1],(z[1]+2*p[1])/3,rtol=0,atol=4e-14)
    d=32*(z[1]-p[1])**2
    assert np.isclose(z[2]+p[2]+n[2]-g[2],d,rtol=0,atol=1e-12)
    W=z[2]+p[2]+n[2]; V=z[3]+p[3]+n[3]
    wmin=np.sqrt(1-2*e)
    temple=d*wmin/(V+d*W)
    dlow=float(Q(480249,131072))*e**12
    conservative=min(wmin**3/72,dlow*wmin**5/12960)
    gfun=lambda v:1-1/(1+2*v)
    # Stable increasing concave local potential 1-exp(-|q|^2).
    wc=6*(gfun(z[1])+2*gfun(p[1])); gc=18*gfun(g[1])
    dc=-48*(z[1]-p[1])**2/((1+2*z[1])*(1+2*p[1])*(3+2*z[1]+4*p[1]))
    assert np.isclose(wc-gc,dc,rtol=0,atol=3e-14) and dc<0
    print(f'epsilon {e:.5f} flux-minus-geometry slope {d:.13g} ratio/eps^12 {d/e**12:.10g} '
          f'concave slope {dc:.13g} nominal Temple-lambda {temple:.10g} analytic sufficient {conservative:.10g}')

if __name__=='__main__':
    a=Q(3,2)*Q(comb(12,6),4**6)
    c=32*a*a;assert c==Q(480249,131072)
    for e in [.03,.0625,.125,.25,.35,.45,.49]:compare(e)
    print('exact leading slope',c)
