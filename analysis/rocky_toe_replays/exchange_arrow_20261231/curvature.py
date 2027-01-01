from geometry import *
def diffusion(r,b):
    m=6+2*r
    return (8-5*r)/(3*m),r/m*(1-b*b+36*(1-r)*b*b/m**2)
def inverse(s,t):
    r=(8-18*s)/(5+6*s)
    m=6+2*r
    return r,(1-m*t/r)/(1-36*(1-r)/m**2)
def test():
    r,x,u=sp.symbols('r x u',real=True)
    S,T=diffusion(r,sp.sqrt(1-x))
    dT=sp.diff(T,r)-sp.diff(T,x)*x*(8/(3*(1-r))+2/r)
    P=(2*r**2+24*r+486)*r*r*x+27*(r-1)*(r*r-8*r+3)
    assert sp.factor(dT-P/(6*(r-1)*(r+3)**4))==0
    assert sp.factor(P.subs(x,4*(1-r)**3/(27*r*r))/(1-r)-(8*r**4+80*r**3+1031*r**2+2040*r-243)/27)==0
    s0,t0=sp.Rational(9,26),sp.Rational(1,26)
    a=(1+u)**2;n=(1-u)/(1+u)
    R,Z2=map(sp.factor,inverse(s0/a**2,t0/n**2))
    f=81*u**5+70*u**4-449*u**3-876*u**2-530*u+232
    assert sp.factor(R-(6+2*R)*t0/n**2-u*f/((u-1)**2*(65*(1+u)**4+27)))==0
    cut=brentq(sp.lambdify(u,f),.2,.29)
    # Static metric -N^2 dt^2 + exp(2l) dx^2. Radial derivative in units M/2=1.
    dr=lambda y:-u**2*sp.diff(y,u)
    l=sp.log(a)
    rr=-2*dr(dr(l))-2*u*dr(l)-(dr(dr(n))-dr(l)*dr(n))/n
    transverse=-dr(dr(l))-3*u*dr(l)-dr(l)**2-(u+dr(l))*dr(n)/n
    tt=dr(dr(n))+2*u*dr(n)+dr(l)*dr(n)
    assert all(sp.simplify(y)==0 for y in (rr,transverse,tt))
    # Non-vacuum control: uniform order tilt changing radially h=1/r
    def residual(h):
        e=1e-4
        def fields(y):
            _,_,s,t,*_=kernel(y)
            return np.array([.5*np.log(float(s0)/s),np.sqrt(float(t0)/t)])
        L,N=fields(h)
        lp,np1=-h*h*(fields(h+e)-fields(h-e))/(2*e)
        lpp,npp=h**4*(fields(h+e)+fields(h-e)-2*fields(h))/e**2-2*h*np.array([lp,np1])
        return [float(-2*lpp-2*h*lp-(npp-lp*np1)/N),float(npp+2*h*np1+lp*np1)]
    samples=[]
    for v in [.001,.05,.1,.2,.28]:
        q,b2=inverse(float(s0)/(1+v)**4,float(t0)*((1+v)/(1-v))**2)
        s,t=diffusion(q,np.sqrt(b2))
        assert 0<q<1 and 0<b2<1 and np.allclose([s,t],[float(s0)/(1+v)**4,float(t0)*((1+v)/(1-v))**2])
        samples.append([v,q,b2])
    return dict(cut=cut,inner_areal_radius_over_M=(1+cut)**2/(2*cut),samples=samples,
       minimal_Ricci_check=residual(.5),bias_squared_slope_at_zero=float(Z2.diff(u).subs(u,0)))
if __name__=='__main__':print(test())
