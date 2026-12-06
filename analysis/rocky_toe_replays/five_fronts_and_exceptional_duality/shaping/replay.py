from cmath import exp,phase
from math import sin,cos,hypot,sqrt,pi

def terms(r,u):
    D,V=1-r*u,-sqrt(2)*r*u
    w=hypot(D,2*V)
    return D,V,w

def hop(a,b,r,u,t):
    D,V,w=terms(r,u)
    c,s=cos(w*t/2),sin(w*t/2)/w
    G=exp(-1j*D*t/2)
    return G*((c+1j*D*s)*a-2j*V*s*b),G*(-2j*V*s*a+(c-1j*D*s)*b)

def replay(x,N):
    h=1/(x*N)
    def f(s): return 10*s**3-15*s**4+6*s**5
    us=[x*f((j+.5)/N) for j in range(N)]
    def e(r,u):
        D,V,w=terms(r,u)
        return -4*r*r*u*u/(D+w)
    def diff(u): return e(-1,u)-e(2,u)
    Hold=(2*pi/3-2*h*sum(map(diff,us)))/diff(x)
    amp=[]; peak=fin=0.
    for r in (2,-1):
        a,b=1.,0.
        for u in us:
            a,b=hop(a,b,r,u,h); peak=max(peak,abs(b)**2)
        D,V,w=terms(r,x)
        cg=sqrt((1+D/w)/2); sg=-V/(w*cg)
        peak=max(peak,(abs(sg)*abs(cg*a+sg*b)+cg*abs(-sg*a+cg*b))**2)
        a,b=hop(a,b,r,x,Hold)
        for u in reversed(us):
            a,b=hop(a,b,r,u,h); peak=max(peak,abs(b)**2)
        fin=max(fin,abs(b)**2); amp.append(a)
        assert abs(abs(a)**2+abs(b)**2-1)<1e-10
    T=Hold+2/x
    return T,peak,fin,phase(amp[0]/amp[1]*exp(-2j*pi/3)),T*peak

for x in (.025,.0125,.00625,.003125,.0015625):
    a=replay(x,8192); b=replay(x,16384)
    assert abs(a[4]-b[4])<1e-6 and b[4]<32*pi/9
    print(x,*b)
