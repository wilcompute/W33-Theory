"""Endpoint-pressure stress no-go; local covariant spacetime-simplex comparison."""
import json
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(1316302)

def data(z,a,m0,k,r):
    L=len(z)//2;y,P=z.reshape(2,L);ell=a+np.roll(y,-1)-y
    assert min(ell)>0
    M=a*m0;U=k*a*(a/ell)**r/(r+1);W=(U+np.roll(U,1))/2
    t=np.arcsinh(P/M)
    for _ in range(18):
        v=np.tanh(t);s2=1-v*v
        val=M*np.sinh(t)+W*(r+1)*v*s2**((r-1)/2)
        der=M*np.cosh(t)+W*(r+1)*s2**((r-1)/2)*(1-r*v*v)
        t-=(val-P)/der
    v=np.tanh(t);s2=1-v*v
    f=s2**((r+1)/2);fp=-(r+1)*v*s2**((r-1)/2)
    assert np.max(abs(M*np.sinh(t)-W*fp-P))<1e-10
    h=M*np.cosh(t)+W*(f-v*fp)
    vr=np.roll(v,-1);fr=np.roll(f,-1)
    J=r*U/(2*ell)*(vr*f+v*fr);tau=r*U/(2*ell)*(f+fr)
    Pd=np.roll(tau,1)-tau
    defect=np.dot(v,h)+np.dot(ell,J)-sum(P)
    exact=np.sum(r*U/2*(vr-v)*(f-fr))
    return dict(y=y,P=P,l=ell,v=v,f=f,h=h,J=J,Pd=Pd,delta=defect,exact=exact,dz=np.r_[v,Pd])
def initial(y,v,a,m0,k,r):
    ell=a+np.roll(y,-1)-y;U=k*a*(a/ell)**r/(r+1); W=(U+np.roll(U,1))/2
    M=a*m0; P=M*v/np.sqrt(1-v*v)+W*(r+1)*v*(1-v*v)**((r-1)/2)
    return np.r_[y,P]

runs=[];controls=[]
for L in (7,12,19):
    for r in (.25,.5,1.):
        for v0 in (.3,.6):
            args=(.8,1.2,.9,r); a,m0,k,r=args;M=a*m0
            ymin=rng.normal(size=L);ymin-=ymin.mean()
            vv=rng.normal(size=L);vv-=vv.mean()
            amp=.06
            Fmin=L*M*np.sqrt(1-v0*v0)+L*k*a/(r+1)*(1-v0*v0)**((r+1)/2)
            gap=M*(1-np.sqrt(1-v0*v0))
            for _ in range(20):
                z0=initial(amp*ymin, v0+amp*vv,*args)
                d0=data(z0,*args);F0=sum(d0["h"])-v0*sum(d0["P"])
                if F0-Fmin<gap*.7:break
                amp/=2
            assert F0-Fmin<gap
            sol=solve_ivp(lambda t,z:data(z,*args)["dz"], (0,35), z0, t_eval=np.linspace(0,35,101),method="DOP853",rtol=3e-11,atol=1e-12)
            assert sol.success
            E=[];P=[];Delta=[];V=[];corr=[];pol=[];impro=[]
            for z in sol.y.T:
                d=data(z,*args);P.append(sum(d["P"]));E.append(sum(d["h"]));Delta.append(d["delta"]);V.append(min(d["v"]))
                assert abs(d["delta"]-d["exact"])<1e-11 and d["delta"]>=-1e-12 and min(d["v"])>0
                ell,p,v,pd=d["l"],d["P"],d["v"],d["Pd"]
                pr=np.roll(p,-1);pdr=np.roll(pd,-1);vr=np.roll(v,-1)
                # Explicit local density improvement, with corresponding bond current.
                F=.1*ell**2+.2*np.sin(p)*pr
                Fdot=.2*ell*(vr-v)+.2*np.cos(p)*pd*pr+.2*np.sin(p)*pdr
                hnew=d["h"]+F-np.roll(F,1);Jnew=d["J"]-Fdot
                newdelta=np.dot(v,hnew)+np.dot(ell,Jnew)-sum(p)
                Poldot=np.dot(vr-v,F)+np.dot(ell,Fdot)
                assert abs(newdelta-d["delta"]+Poldot)<1e-11
                pol.append(np.dot(ell,F));corr.append(Poldot);impro.append(newdelta)
                if len(controls)%20==0:
                    # Independent directional derivative of each node energy.
                    eps=1e-6
                    fd=(data(z+eps*d["dz"],*args)["h"]-data(z-eps*d["dz"],*args)["h"])/(2*eps)
                    ward=np.max(abs(fd+d["J"]-np.roll(d["J"],1)))
                    assert ward<1e-7
                else:ward=0.
                controls.append(dict(L=L,r=r,defect_identity=float(abs(d["delta"]-d["exact"])),improvement_identity=float(abs(newdelta-d["delta"]+Poldot)),local_energy_finite_difference=float(ward)))
            avg=np.trapezoid(Delta,sol.t)/sol.t[-1]
            avg2=np.trapezoid(impro,sol.t)/sol.t[-1]
            boundary=(pol[-1]-pol[0])/sol.t[-1]
            assert avg>0 and max(np.abs(np.array(E)-E[0]))<2e-8 and max(np.abs(np.array(P)-P[0]))<1e-10
            runs.append(dict(L=L,r=r,v0=v0,sublevel_excess=float(F0-Fmin),positive_velocity_gap=float(gap),min_speed=float(min(V)),mean_defect=float(avg),mean_improved_defect=float(avg2),polarization_boundary=float(boundary),time_average_identity_residual=float(abs(avg2-avg+boundary)),energy_drift=float(max(np.abs(np.array(E)-E[0]))),momentum_drift=float(max(np.abs(np.array(P)-P[0])))))
# Exact quadratic-pressure sinus profile formula and continuum scaling.
smooth=[]
for L in (16,32,64,128,256,512):
    a=2*np.pi/L;v0=.4;eps=.3;k=.8;r=1.;args=(a,1.2,k,r)
    v=v0+eps*np.sin(np.arange(L)*a);z=initial(np.zeros(L),v,*args)
    d=data(z,*args);pred=k*a*L*v0*eps**2*np.sin(np.pi/L)**2
    assert abs(d["delta"]-pred)<1e-10
    smooth.append(dict(L=L,a=a,defect=float(d["delta"]),formula=float(pred),scaled=float(d["delta"]/a**2)))
# Covariant 1+1 spacetime triangle action, analytic vertex forces and Lorentz identity.
eta=np.diag([-1.,1.])
def tri(x,q,chi,m0=1.2,k=.8,lam=.7,m=.6,g=.4):
    B=np.stack([x[1]-x[0],x[2]-x[0]],axis=1);vol=abs(np.linalg.det(B))/2
    N=np.vstack([-np.linalg.inv(B).sum(axis=0),np.linalg.inv(B)])
    # gradients of barycentric coordinates are rows of inverse B.
    fp=q@N;cp=chi@N;n2=cp@eta@cp
    assert n2>0
    n=np.sqrt(n2)
    # symmetric positive barycentric quadrature, constant gradients; average nodal potentials.
    V=np.mean(m*m*q*q/2+g*q**4/4); M=m0+lam*np.mean(q*q)/2
    rho=M*n+k*n*n/2;mu=M+k*n
    Lag=-(fp@eta@fp)/2-V-rho
    T=np.outer(eta@fp,fp)+mu/n*np.outer(eta@cp,cp)+Lag*np.eye(2)
    F=vol*N@T
    # T mixed -> contravariant symmetric
    return vol*Lag,F,T@eta
triangles=[]
for i in range(180):
    x=np.array([[0.,0.],[.4,.65],[1.,.15]])+rng.normal(size=(3,2))*.05+rng.normal(size=2)
    q=.5*x[:,0]+.7*x[:,1]+rng.normal(size=3)*.1
    chi=x[:,1]+.1*x[:,0]
    S,F,T=tri(x,q,chi)
    rap=rng.uniform(-1.2,1.2);B=np.array([[np.cosh(rap),np.sinh(rap)],[np.sinh(rap),np.cosh(rap)]])
    x2=x@B.T+rng.normal(size=2)
    S2,F2,T2=tri(x2,q,chi)
    # infinitesimal Lorentz generator δx=(x^1,x^0)
    moment=np.sum(F*x[:,::-1]);trans=np.max(abs(F.sum(0)));sym=np.max(abs(T-T.T))
    # full coordinate force equals derivative of action via independent FD
    v=rng.normal(size=(3,2));h=1e-6
    fd=(tri(x+h*v,q,chi)[0]-tri(x-h*v,q,chi)[0])/(2*h)
    fe=abs(fd-np.sum(F*v))
    assert max(abs(S-S2),moment,trans,sym,np.max(abs(T2-B@T@B.T)))<1e-10 and fe<1e-7
    triangles.append(dict(action_invariance=float(abs(S-S2)),boost_generator=float(abs(moment)),translation=float(trans),stress_symmetry=float(sym),stress_transform=float(np.max(abs(T2-B@T@B.T))),force_fd=float(fe)))
print(json.dumps(dict(runs=runs,controls=controls,smooth=smooth,spacetime_triangles=triangles),indent=2))
