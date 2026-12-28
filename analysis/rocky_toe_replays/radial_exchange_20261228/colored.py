"""Lift a numerical one-node Einstein-Yang-Mills solution to a local 27 by 3 frame."""
from shoot import run,score,rhs
from scipy.optimize import brentq
from scipy.integrate import quad
import numpy as np
from scipy.special import lpmv,gammaln
import json

L=4.
omega=5.
ell=9
lam=ell*(ell+1)/2
H=2.
def solve(R):
    x=brentq(lambda z:score(z,R),.3,.4,xtol=1e-14)
    sol=run(x,R)
    assert sol.success and sol.t[-1]==R
    nodes=int(np.count_nonzero(np.diff(np.sign(sol.y[1]))))
    assert nodes==1
    return dict(R=R,w_h=x,m_R=float(sol.y[0,-1]),S_h=float(np.exp(-sol.y[3,-1])),nodes=nodes),sol

tab=[solve(R) for R in (80,160,320,640)]
data,s=tab[-1]
x=data['w_h']
back=run(x,1.85,eps=-1e-6)
assert back.success
def fields(r):
    if abs(r-H)<1.001e-6:
        p=x*(x*x-1)/(H-(1-x*x)**2/H)
        return np.array([1,x,p,0])+(r-H)*np.array([(1-x*x)**2/8,p,0,p*p])
    return (s if r>H else back).sol(r)

def coeff(r):
    m,w,p,l=fields(r)
    S=np.exp(l-s.y[3,-1])
    N=1-2*m/r
    f=(1-w)/2
    df=-p/2
    mp=N*p*p+(1-w*w)**2/(2*r*r)
    A=2-S*S*N
    dA=-S*S*((1-N-2*mp)/r+4*p*p*N/r)
    B=S*np.sqrt(1-N)
    u=A*3/(L*omega)**2
    du=dA*3/(L*omega)**2
    v=(3*(r/L)**2-2*f*(1-f))/lam
    dv=(6*r/L**2-2*df*(1-2*f))/lam
    z=1-u-v
    spare=3*(1-B*B/A)/L**2-2*df**2/(4*f*(1-f))-du**2/(4*u)-dv**2/(4*v)-(du+dv)**2/(4*z)
    assert min(f,1-f,u,v,z,spare)>0
    return f,u,v,z,spare,B/A,np.sqrt(spare/z)

def harmonic(t,p):
    k=ell
    y=[lpmv(0,k,np.cos(t))]
    for j in range(1,k+1):
        a=np.sqrt(2)*np.exp(.5*(gammaln(k-j+1)-gammaln(k+j+1)))*lpmv(j,k,np.cos(t))
        y.extend([a*np.cos(j*p),a*np.sin(j*p)])
    return np.array(y)

def frame(t,r,theta,phi):
    f,u,v,z,*_=coeff(r)
    T=t+quad(lambda a:coeff(a)[5],2,r)[0]
    h=quad(lambda a:coeff(a)[6],2,r)[0]
    U=1j*np.array([[np.cos(theta),np.sin(theta)*np.exp(-1j*phi)],
                   [np.sin(theta)*np.exp(1j*phi),-np.cos(theta)]])
    F=np.zeros((27,3),complex)
    F[:2,:2]=np.sqrt(1-f)*np.eye(2)
    F[2:4,:2]=np.sqrt(f)*U
    F[4:,2]=np.r_[np.sqrt(u)*np.array([np.cos(omega*T),np.sin(omega*T)]),
                   np.sqrt(v)*harmonic(theta,phi),np.sqrt(z)*np.array([np.cos(h),np.sin(h)])]
    return F

def check(r):
    y=np.array([.12,r,1.2,.36])
    F=frame(*y)
    J=np.array([(frame(*(y+d))-frame(*(y-d)))/2e-5 for d in np.eye(4)*1e-5])
    assert np.allclose(F.conj().T@F,np.eye(3))
    Q=np.einsum('aji,bjk->abik',J.conj(),(np.eye(27)-F@F.conj().T)@J)
    g=L*L*np.trace(Q,axis1=2,axis2=3).real/3
    g[0,0]-=2
    m,w,p,l=fields(r)
    S=np.exp(l-s.y[3,-1])
    N=1-2*m/r
    target=np.diag([-N*S*S,1,r*r,(r*np.sin(y[2]))**2])
    target[1,0]=target[0,1]=S*np.sqrt(1-N)
    err=float(abs(g-target).max())
    G=Q-Q.swapaxes(0,1)
    c=np.linalg.norm(G[1,2]@G[2,3]-G[2,3]@G[1,2])
    # Frobenius norms of radial and angular SU(2) field strength
    ferr=max(abs(np.linalg.norm(G[1,2])-abs(p)/np.sqrt(2)),
             abs(np.linalg.norm(G[2,3])-abs(1-w*w)*np.sin(y[2])/np.sqrt(2)))
    assert err<1e-6 and ferr<1e-7 and c>1e-6
    return dict(r=r,N=N,g_error=err,F_error=ferr,commutator=c)
def residual(r):
    def flux(t):
        m,w,p,l=fields(t)
        return np.array([m,l,w,np.exp(l)*(1-2*m/t)*p])
    m,w,p,l=fields(r)
    d=.0001
    diff=(flux(r+d)-flux(r-d))/(2*d)
    return float(max(abs(diff-[(1-2*m/r)*p*p+(1-w*w)**2/(2*r*r),2*p*p/r,p,np.exp(l)*w*(w*w-1)/r**2])))
if __name__=='__main__':
    grid=np.linspace(1.9,4,211)
    rows=[check(r) for r in (1.9,1.99,2.,2.01,2.5,3.,4.)]
    res=max(residual(r) for r in np.geomspace(2.01,500,150))
    assert res<1e-6
    print(json.dumps(dict(shooting=[a for a,b in tab],frame=rows,radial_margin=min(coeff(r)[4] for r in grid),
                          maximum_flux_residual=res),indent=2))
