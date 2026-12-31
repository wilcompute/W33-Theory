"""Weak spin-2 source: triaxial virial binding, gravitational cross-stress, TT radiation and null bending."""
import json
import numpy as np
from scipy.integrate import quad
from scipy.special import spherical_jn
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
rng=np.random.default_rng(1316902)
def shape(axes):
    a=np.array(axes);prod=np.prod(a)
    def dd(u):return np.sqrt(np.prod(a*a+u))
    I=quad(lambda u:1/dd(u),0,np.inf,epsabs=1e-11)[0]
    A=np.array([prod*quad(lambda u:1/((x*x+u)*dd(u)),0,np.inf,epsabs=1e-11)[0] for x in a])
    assert abs(sum(A)-2)<1e-9 and abs(A@(a*a)-prod*I)<1e-9
    return I,A
def ball_quad():
    r,w=leggauss(16);r=(r+1)/2;w=w/2
    u,wu=leggauss(16);az=np.arange(32)*2*np.pi/32
    x=np.stack(np.broadcast_arrays(r[:,None,None]*np.sqrt(1-u[None,:,None]**2)*np.cos(az)[None,None,:],
                                     r[:,None,None]*np.sqrt(1-u[None,:,None]**2)*np.sin(az)[None,None,:],
                                     r[:,None,None]*u[None,:,None]),axis=-1).reshape(-1,3)
    weights=np.broadcast_to((w*r*r)[:,None,None]*wu[None,:,None]*2*np.pi/32,(16,16,32)).ravel()
    return x,weights
b,w=ball_quad();ellips=[]
for axes in ([1.,1.,1.],[1.4,.8,.7],[2.,1.2,.5],[3.,.7,.4]):
    a=np.array(axes);I,A=shape(a);vol=4*np.pi*np.prod(a)/3;M=1.;rho=M/vol
    x=b*a;ww=w*np.prod(a)
    for G in (.04,.01,.0025,.000625):
        phi=-np.pi*G*rho*np.prod(a)*I+np.pi*G*rho*(x*x)@A
        pressure=np.pi*G*rho*rho*A*a*a*(1-np.sum(b*b,axis=1))[:,None]
        W=-3*G*M*M*I/10
        Wnum=.5*np.dot(ww,rho*phi);TrP=np.dot(ww,pressure.sum(1))
        assert abs(W-Wnum)<1e-10 and abs(W+TrP)<1e-10
        # Each pressure integrates the corresponding tensor virial, not merely trace.
        Pvec=ww@pressure
        gravdiag=-(2*np.pi*G*rho*rho)*(ww@(x*x))*A
        assert max(abs(Pvec+gravdiag))<1e-10
        # Formal weak-field metric evaluated with exact algebraic factors to display O(G²) residual;
        # only first post-Newtonian coefficient is claimed.
        sqrtg=(1-2*phi)**1.5;N=1+phi;epsilon=.2*pressure.sum(1)
        bare=np.dot(ww,sqrtg*rho);U=np.dot(ww,sqrtg*epsilon)
        Mk=np.dot(ww,N*sqrtg*(rho+epsilon+pressure.sum(1)))
        pred=bare+U+W
        bad=np.dot(ww,N*sqrtg*(rho+epsilon))
        ellips.append(dict(axes=axes,G=G,shape_factors=A.tolist(),binding=float(W),Komar=float(Mk),PN_inertial=float(pred),residual=float(Mk-pred),residual_over_G2=float((Mk-pred)/G**2),omitted_stress_error=float(bad-pred),virial_residual=float(abs(W+TrP))))
# Smooth Gaussian pair cross gravitational stress, independent Fourier integral convergence to point limit.
cross=[]
for dist in (.7,1.,2.):
    m1=.7;m2=1.3;G=.05
    for rel in (.3,.15,.07,.03,.015):
        s=rel*dist
        j0=quad(lambda k:np.exp(-s*s*k*k)*spherical_jn(0,k*dist),0,10/s,epsabs=1e-9,limit=1000)[0]
        j2=quad(lambda k:np.exp(-s*s*k*k)*spherical_jn(2,k*dist),0,10/s,epsabs=1e-9,limit=1000)[0]
        pref=2*G*m1*m2/(3*np.pi)
        diag=pref*np.array([-j0+2*j2,-j0+2*j2,-j0-4*j2])
        target=-G*m1*m2/dist
        # Cross trace = pair gravitational potential energy for gaussian sources.
        from scipy.special import erf
        Wgauss=target*erf(dist/(2*s))
        assert abs(sum(diag)-Wgauss)<1e-9
        cross.append(dict(r=dist,sigma_over_r=rel,transverse=float(diag[0]),longitudinal=float(diag[2]),point_target=target,longitudinal_ratio=float(diag[2]/target),trace=float(sum(diag)),Wgauss=float(Wgauss)))
# Exact binary integrated source and two TT polarizations. Cross stress necessary.
radiation=[];u,wu=leggauss(24);theta=np.arange(48)*2*np.pi/48
directions=np.array([(np.sqrt(1-z*z)*np.cos(p),np.sqrt(1-z*z)*np.sin(p),z) for z in u for p in theta])
weight=np.repeat(wu,48)*2*np.pi/48
for m1,m2,r,G in ((1.,1.,10.,.05),(1.,2.,9.,.03),(.5,2.,20.,.1)):
    mu=m1*m2/(m1+m2);Omega=np.sqrt(G*(m1+m2)/r**3)
    for t in np.linspace(0,2*np.pi/Omega,7):
        n=np.array([np.cos(Omega*t),np.sin(Omega*t),0]);s=np.array([-n[1],n[0],0])
        Tkin=mu*r*r*Omega**2*np.outer(s,s)
        Tg=-G*m1*m2/r*np.outer(n,n)
        Idd=2*mu*r*r*Omega**2*(np.outer(s,s)-np.outer(n,n))
        assert np.max(abs(Tkin+Tg-Idd/2))<1e-14
        Tdkin=-mu*r*r*Omega**3*(np.outer(n,s)+np.outer(s,n));Td=2*Tdkin
        full=0.;bad=0.
        for nh,dw in zip(directions,weight):
            P=np.eye(3)-np.outer(nh,nh)
            def TT(S):return P@S@P-P*np.trace(P@S)/2
            full+=dw*np.sum(TT(Td)**2)*G/(2*np.pi)
            bad+=dw*np.sum(TT(Tdkin)**2)*G/(2*np.pi)
        target=32/5*G*mu*mu*r**4*Omega**6
        assert abs(full-target)<1e-12 and abs(bad/full-.25)<1e-12
        radiation.append(dict(m1=m1,m2=m2,r=r,t=float(t),source_residual=float(np.max(abs(Tkin+Tg-Idd/2))),full_flux=float(full),formula=target,omission_ratio=float(bad/full)))
# Light deflection through exact exterior ellipsoid potential: integrate gradient along unperturbed z ray.
light=[]
for axes in ([1.,1.,1.],[2.,.8,.7],[.7,1.5,2.]):
    a=np.array(axes);G=.015;M=1.;rho=3*M/(4*np.pi*np.prod(a))
    def gradx(b,z):
        x=np.array([b,0.,z])
        lam=brentq(lambda u:np.sum(x*x/(a*a+u))-1,0,np.dot(x,x)+1)
        amin=min(a*a);scale=lam+amin;shift=(a*a-amin)/scale
        I=quad(lambda t:np.sqrt(t)/((1+shift[0]*t)*np.sqrt(np.prod(1+shift*t))),0,1,epsabs=1e-11)[0]/scale**1.5
        return 2*np.pi*G*rho*np.prod(a)*b*I
    for impact in (3.,6.,12.):
        # leading light deflection 2∫∇perp Phi dz; scalar conformal metric potential cancels.
        gr=4*quad(lambda z:gradx(impact,z),0,np.inf,epsabs=1e-9,limit=100)[0]
        point=4*G*M/impact
        if axes==[1.,1.,1.]:assert abs(gr-point)<1e-7
        light.append(dict(axes=axes,impact=impact,spin2_deflection=gr,point_limit=point,ratio=gr/point,conformal_deflection=0.))
# Actual pointwise local gravitational energy and stress exchange for smooth moving sources.
local=[]
from scipy.special import erf
G=.04;sig=.55; masses=np.array([.8,1.1]); x0=np.array([[-.6,.2,0],[.4,-.1,.3]])
vel=np.array([[.02,.03,-.01],[-.03,.01,.02]])
def smooth_fields(x,t):
    dr=x-x0-t*vel;rr=np.linalg.norm(dr,axis=1);z=rr/(np.sqrt(2)*sig)
    rho=masses*np.exp(-z*z)/(2*np.pi*sig*sig)**1.5
    phi=-G*masses*erf(z)/rr
    gf=(G*masses*(erf(z)-np.sqrt(2/np.pi)*rr/sig*np.exp(-z*z))/rr**3)[:,None]*dr
    pot=sum(phi);grad=gf.sum(0);pd=-np.sum(gf*vel);masscurrent=rho@vel
    energy=sum(rho)*pot+grad@grad/(8*np.pi*G)
    flux=masscurrent*pot-pd*grad/(4*np.pi*G)
    stress=(np.outer(grad,grad)-np.eye(3)*(grad@grad)/2)/(4*np.pi*G)
    return energy,flux,stress,sum(rho)*grad,masscurrent@grad
for _ in range(60):
    x=rng.normal(size=3);t=rng.normal();eps=2e-5
    fields=smooth_fields(x,t)
    ed=(smooth_fields(x,t+eps)[0]-smooth_fields(x,t-eps)[0])/(2*eps)
    div=0.;sd=np.zeros(3)
    for i in range(3):
        dx=np.eye(3)[i]*eps;fp=smooth_fields(x+dx,t);fm=smooth_fields(x-dx,t)
        div+=(fp[1][i]-fm[1][i])/(2*eps);sd+=(fp[2][:,i]-fm[2][:,i])/(2*eps)
    se=np.max(abs(sd-fields[3]));ee=abs(ed+div-fields[4])
    assert se<1e-7 and ee<1e-7
    local.append(dict(stress_divergence=float(se),energy_work=float(ee)))
print(json.dumps(dict(ellipsoid=ellips,cross_stress=cross,radiation=radiation,light=light,local_ward=local),indent=2))
