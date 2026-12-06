"""Standard-library replay of H27 pulse arithmetic and checkerboard paths."""
from cmath import exp as cexp
from fractions import Fraction
from math import pi, sqrt, sin, cos, factorial

def freq(r,x,u):
    return sqrt((1-r*u)**2+8*r*r*x*x)

def evolve(r,x,u,T):
    dev=1-r*u
    w=freq(r,x,u)
    h=w*T/2
    g=cexp(-1j*dev*T/2)*(cos(h)+1j*dev/w*sin(h))
    p=8*r*r*x*x/w**2*sin(h)**2
    assert abs(abs(g)**2+p-1)<1e-12
    return g,p

def peak(r,x,u):
    return 8*r*r*x*x/freq(r,x,u)**2

def pulse(m):
    R=((m-1)/m)**2
    A,B,C=36-9*R,4+2*R,1-R
    x=2*C/(B+sqrt(B*B-4*A*C))
    w=freq(-1,x,x)
    phi=pi*(3*m*x/w-1)
    count=round((2*pi/3)/phi)
    T=2*pi*m/w
    a, p=evolve(2,x,x,T*count)
    b, q=evolve(-1,x,x,T*count)
    err=count*phi-2*pi/3
    assert max(p,q)<1e-19
    assert abs(a/b-cexp(1j*(err+2*pi/3)))<3e-10
    worst=[]
    for sign in (-1,1):
        xx=x*(1+.001*sign)
        aa, pp=evolve(2,xx,xx,T*count)
        bb, qq=evolve(-1,xx,xx,T*count)
        worst.append((max(pp,qq),abs((aa/bb)/cexp(1j*(err+2*pi/3))-1)))
    return x,count,T*count,max(peak(r,x,x) for r in (-1,2)),err,4/9*(1-cos(err)),tuple(map(max,zip(*worst)))

def engineered(m):
    q=2/(9*m)
    u=2*q*q+q*sqrt(1+4*q*q)
    x=sqrt((2*u-u*u)/8)
    T=2*pi*m/freq(-1,x,u)
    a,p=evolve(2,x,u,T)
    b,r=evolve(-1,x,u,T)
    assert max(p,r)<1e-22 and abs(a/b-cexp(2j*pi/3))<1e-10
    return x,u,T,max(peak(j,x,u) for j in (-1,2))

def verify_modular_obstruction():
    # Necessity from m^2-n^2 and n^2+2m^2, in variables U=9 z, K=9 y.
    # Squares being integer ensure rational U is integer before this step.
    assert all((6*U*K-27*K*K)%81 or (U*U+18*K*K)%27
               for U in range(81) for K in range(81) if K%3)

def checker(L):
    full=(1<<(L*L))-1
    edges=[]
    for i in range(L):
        for j in range(L):
            v=1<<(i*L+j)
            for y in (1<<(i*L+(j+1)%L),1<<(((i+1)%L)*L+j)):
                edges.append(v|y)
    cut=lambda S:sum((e&S).bit_count()==1 for e in edges)
    layer={0:(1,Fraction(1))}
    for level in range(L*L//2):
        nxt={}
        for S,(n,w) in layer.items():
            for e in edges:
                if S&e: continue
                R=S|e
                c=cut(R) if R!=full else 1
                k,v=nxt.get(R,(0,Fraction(0)))
                nxt[R]=(k+n,v+w/c)
        layer=nxt
        print("checker layer, states:",level+1,len(layer))
    n,w=layer[full]
    return n,n//factorial(L*L//2),w

if __name__=="__main__":
    verify_modular_obstruction()
    print("t/d, periods, dT, peak leakage, phase error, infidelity, (+/-0.1% amplitude leakage, phase deviation abs):")
    for m in (10,20,40,80,160,320):
        row=pulse(m)
        if m>=20:
            assert row[1]==m//2-2
        if m>=320:
            assert abs(m*m*row[4]-44*pi/27)<.15
            assert abs(row[2]*row[3]-32*pi/9)<.2
        print(m,row)
    print("engineered t/d, s/d, dT, peak leakage:")
    for m in (10,20,40,80,160,320):
        row=engineered(m)
        if m>=320:
            assert abs(row[2]*row[3]-32*pi/9)<.1
        print(m,row)
    n,match,w=checker(4)
    assert match==272 and n==272*factorial(8)
    print("checker histories, matchings, weight:",n,match,w,float(w))
