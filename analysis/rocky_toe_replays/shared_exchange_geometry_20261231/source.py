"""Conformal scalar gravity comparator: actual hydrostatic stars, binding equivalence and local stability."""
import json
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.linalg import eigvalsh
G=1/(4*np.pi);m=1.;kap=1.
def star(nc,gamma,boundary=1.):
    yc=(1+nc)**(-1/gamma)
    def src(y):
        n=max(0.,y**(-gamma)-1)
        return y**(4*gamma-1)*(n-n*n)
    x0=1e-7
    def fun(x,z):return [z[1],src(z[0])-2*z[1]/x]
    def surf(x,z):return z[0]-1.
    surf.terminal=True;surf.direction=1
    sol=solve_ivp(fun,[x0,100],[yc+src(yc)*x0*x0/6,src(yc)*x0/3],events=surf,rtol=2e-11,atol=1e-13,dense_output=True,max_step=.03)
    assert len(sol.t_events[0])
    xs=sol.t_events[0][0];yp=sol.y_events[0][0][1]
    phis=boundary/(1+xs*yp);scale=np.sqrt(4*np.pi*G*gamma*m*m/kap)*phis**(2*gamma-1)
    R=xs/scale;flux=R*R*phis*scale*yp/G
    def fields(r):
        y,dy=sol.sol(max(x0,r*scale));phi=phis*y;dphi=phis*scale*dy
        n=max(0.,y**(-gamma)-1);a=phi**gamma
        rho=n+n*n/2;pr=n*n/2;sig=gamma*phi**(4*gamma-1)*(rho-3*pr)
        return phi,dphi,n,a,rho,pr,sig
    def inte(f):return quad(lambda r:f(*fields(r))*4*np.pi*r*r,0,R,epsabs=1e-11,epsrel=3e-10,limit=150)[0]
    massmat=inte(lambda p,dp,n,a,rho,pr,s:a**4*rho)
    grad=inte(lambda p,dp,n,a,rho,pr,s:dp*dp/(8*np.pi*G))
    gradout=G*flux*flux/(2*R)
    E=massmat+grad+gradout
    Q=inte(lambda p,dp,n,a,rho,pr,s:s)
    N=inte(lambda p,dp,n,a,rho,pr,s:a**3*n)
    virial=inte(lambda p,dp,n,a,rho,pr,s:3*a**4*pr)-grad-gradout
    # General conformal identity E=∫(A/A'+boundary-phi)σ.
    pred=inte(lambda p,dp,n,a,rho,pr,s:(p/gamma+boundary-p)*s)
    mismatch=E-boundary*Q/gamma
    mismatchpred=(1-1/gamma)*inte(lambda p,dp,n,a,rho,pr,s:(boundary-p)*s)
    assert abs(Q-flux)<1e-8*max(1,Q)
    assert abs(E-pred)<1e-8*max(1,E) and abs(virial)<1e-8*max(1,E)
    assert abs(mismatch-mismatchpred)<1e-8*max(1,E)
    return dict(nc=nc,gamma=gamma,boundary=boundary,radius=R,central_phi=phis*yc,surface_phi=phis,E=E,Q=Q,N=N,binding=E-N,field_energy=grad+gradout,virial=virial,flux_error=abs(Q-flux),identity_error=abs(E-pred),equivalence_ratio=E/(boundary*Q/gamma),mismatch=mismatch,mismatch_pred=mismatchpred),fields
rows=[];stable=[]
for gamma in (.5,1.,2.):
    for nc in (.01,.05,.15,.3,.6):
        r,f=star(nc,gamma);rows.append(r)
        if gamma==1:
            assert abs(r["E"]-r["Q"])<1e-8
            # Static energy Hessian at fixed baryon number and fixed support, radial finite-volume Schur complement.
            R=r["radius"]
            for N in (40,80,160):
                h=R/N;rs=(np.arange(N)+.5)*h
                vals=np.array([f(x) for x in rs]);phi=vals[:,0];n=vals[:,2];nu=phi**3*n
                w=4*np.pi*((np.arange(1,N+1)*h)**3-(np.arange(N)*h)**3)/3
                K=np.zeros((N,N))
                for j in range(N-1):
                    c=((j+1)*h)**2/(G*h);K[j,j]+=c;K[j+1,j+1]+=c;K[j,j+1]-=c;K[j+1,j]-=c
                # exterior harmonic relaxation, effective boundary at final center
                K[-1,-1]+=rs[-1]/G
                K=K/np.sqrt(w[:,None]*w[None,:])
                enu=kap/phi**2;ec=m-2*kap*n;epp=3*kap*nu*nu/phi**4
                v=ec*np.sqrt(w)/enu
                sc=K+np.diag(epp-ec*ec/enu)+np.outer(v,v)/np.sum(w/enu)
                eig=eigvalsh(sc,subset_by_index=[0,0])[0]
                stable.append(dict(nc=nc,N=N,min_schur=float(eig)))
# On-shell boundary response at fixed N in the affine comparator: central density is invariant under scaling,
# phi∞ changes star size and coordinate number integral cancels exactly for gamma=1.
response=[]
for nc in (.05,.3,.6):
    r0,_=star(nc,1.)
    rp,_=star(nc,1.,1.0001);rm,_=star(nc,1.,.9999)
    deriv=(rp["E"]-rm["E"])/.0002
    assert abs(rp["N"]-rm["N"])<1e-8 and abs(deriv-r0["Q"])<1e-7
    response.append(dict(nc=nc,E=r0["E"],derivative=deriv,N_error=abs(rp["N"]-rm["N"])))
print(json.dumps(dict(stars=rows,radial_hessian=stable,boundary_response=response),indent=2))
