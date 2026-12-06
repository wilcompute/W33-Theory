import numpy as np
from math import ceil, floor, log, pi, sqrt
from scipy.linalg import eigh_tridiagonal

print("side, kappa, number of certified box momenta, actual shell momenta")
for L,k in ((48,.25),(128,.2),(256,.1),(512,.12)):
    lo=ceil(5*k*L/(8*pi)); hi=floor(3*k*L/(4*pi))
    yz=floor(k*L/(8*pi))
    n=max(0,hi-lo+1)*(2*yz+1)**2
    if n:
        for x in range(lo,hi+1):
            for y in range(-yz,yz+1):
                for z in range(-yz,yz+1):
                    w=2*np.linalg.norm(np.sin(pi*np.array([x,y,z])/L))
                    assert k<=w<=2*k
    m=floor(L*k/2)+2
    a=np.arange(-m,m+1)
    val=np.sin(pi*a/L)**2
    ws=2*np.sqrt(val[:,None,None]+val[None,:,None]+val[None,None,:])
    tot=int(((ws>=k)&(ws<=2*k)).sum())
    assert tot>=n
    print(L,k,n,tot)

c=.22; a=c/5
print("log L, scaled first-mode error bound excluding constant")
prev=1.
for x in (8,16,32,64):
    b=(a/x)*np.exp((4-c/a)*x)
    assert b<prev
    prev=b
    print(x,b)

print("1D wall example: g, weighted centroid, residue, relative squared residual")
for g in (.45,.7,1.):
    n=1600
    h=pi/3
    x=np.linspace(-h,h,n+2)[1:-1]
    d=x[1]-x[0]
    diag=g*g/(d*d)+x*x/(2*g*g)
    off=np.full(n-1,-g*g/(2*d*d))
    en,f=eigh_tridiagonal(diag,off,select='i',select_range=(0,0))
    E=en[0]; psi=f[:,0]
    Y=x*psi
    u=(diag-E)*Y
    u[1:]+=off*Y[:-1]; u[:-1]+=off*Y[1:]
    m0=np.dot(Y,Y); m1=np.dot(Y,u)
    ms=g*g/2
    q=np.dot(u-Y,u-Y)/ms
    assert abs(m1/ms-1)<2e-5
    assert 0<m0<=ms+1e-8 and 1-m0/ms<=sqrt(q)+2e-5
    assert m1/m0>=1-2e-5
    print(g,m1/m0,m0/ms,q)
