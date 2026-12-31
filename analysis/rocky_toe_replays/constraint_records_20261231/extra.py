"""Quiet-birth locality obstruction and reversible oscillator record transfer."""
import json
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad
from scipy.optimize import brentq

def powmat(K, p):
    d,U=eigh(K)
    assert d.min()>0
    return (U*d**p)@U.T

def cycle_graph(n):
    L=np.zeros((n,n))
    for j in range(n):
        k=(j+1)%n
        L[j,j]+=1; L[k,k]+=1; L[j,k]-=1;L[k,j]-=1
    return L

def grid_graph(n):
    L=cycle_graph(n); I=np.eye(n)
    return np.kron(L,I)+np.kron(I,L)

def finite(L,mu,omega,kappa,label):
    n=len(L)
    Ko=np.zeros((n+1,n+1)); Ko[:n,:n]=L+mu**2*np.eye(n); Ko[n,n]=omega**2
    u=np.zeros(n+1);u[0]=1;u[-1]=-1
    Kn=Ko+kappa*np.outer(u,u)
    V0=powmat(Ko,-.5)/2; V1=powmat(Kn,-.5)/2
    P0=powmat(Ko,.5)/2; P1=powmat(Kn,.5)/2
    A=powmat(Kn,-.25)@powmat(Ko,.25)
    B=np.linalg.inv(A).T
    n1=n+1;zero=np.zeros_like(A)
    S=np.block([[A,zero],[zero,B]])
    J=np.block([[zero,np.eye(n1)],[-np.eye(n1),zero]])
    err=max(np.max(abs(A@V0@A.T-V1)),np.max(abs(B@P0@B.T-P1)),np.max(abs(S@J@S.T-J)))
    assert err < 2e-12
    d,U=eigh(Ko); wu=U.T@u
    def integrand(t,j):
        Rj=np.dot(U[j,:],wu/(d+t*t))
        uRu=np.dot(wu,wu/(d+t*t))
        return kappa/np.pi*Rj**2/(1+kappa*uRu)
    target=np.diag(V0-V1)
    pred=np.array([quad(integrand,0,np.inf,args=(j,),epsabs=1e-13,epsrel=1e-11)[0] for j in range(n+1)])
    err2=np.max(abs(target-pred))
    assert err2<2e-11
    assert pred.min()>0
    # Any channel leaving the old site's marginal untouched has fidelity (squared convention)
    # at most the classical fidelity between its position distribution and target.
    v0=np.diag(V0);v1=np.diag(V1)
    bound=2*np.sqrt(v0*v1)/(v0+v1)
    assert np.max(bound)<=1+1e-14
    return dict(graph=label,n=n,mu=mu,omega=omega,kappa=kappa,min_old_variance_drop=float(pred[:n].min()),max_old_variance_drop=float(pred[:n].max()),covariance_transport_residual=float(err),integral_max_residual=float(err2),old_variance_drop=pred[:n].tolist(),local_channel_fidelity_cap=bound[:n].tolist())

def chain(mu,omega,kappa,distances):
    D0=np.sqrt(mu*mu*(mu*mu+4))
    eta0=2*np.arcsinh(mu/2)
    denominator0=1+kappa*(1/D0+1/omega**2)
    asymp=kappa/(2*np.sqrt(2*np.pi)*D0**1.5*denominator0)
    vals=[]
    for r in distances:
        def integrand(y):
            t=y/np.sqrt(r)
            b=mu*mu+t*t
            D=np.sqrt(b*(b+4))
            eta=2*np.arcsinh(np.sqrt(b)/2)
            denom=1+kappa*(1/D+1/(omega**2+t*t))
            return kappa/np.pi*np.exp(-2*r*(eta-eta0))/(D*D*denom)
        scaled=quad(integrand,0,np.inf,epsabs=1e-13,epsrel=1e-12)[0]
        vals.append(dict(r=r,scaled_drop=scaled,asymptotic_ratio=scaled/asymp,log_drop=np.log(scaled)-2*eta0*r-.5*np.log(r)))
    assert abs(vals[-1]['asymptotic_ratio']-1)<.002
    return dict(mu=mu,omega=omega,kappa=kappa,eta0=eta0,asymptotic_constant=asymp,values=vals)

def bits(nu):
    a=nu+.5;b=nu-.5
    return (a*np.log(a)-b*np.log(max(b,1e-300)))/np.log(2)

def syms(V):
    n=len(V)//2
    J=np.block([[np.zeros((n,n)),np.eye(n)],[-np.eye(n),np.zeros((n,n))]])
    return np.sort(np.abs(np.linalg.eigvals(1j*J@V)))[::2]

def loss(f,r):
    v=np.cosh(2*r)/2;c=np.sinh(2*r)/2
    a=.5+(v-.5)*f
    b=v-c*c*f/a
    nu=np.sqrt(v*b)
    return float(bits(v)-bits(nu))

def witnesses():
    rng=np.random.default_rng(111);results=[];err=0
    # TMS probes on W out of N modes; homodyne a general real unit quadrature
    for N,W in [(4,1),(8,3),(30,24)]:
        for r in [.25,1.,2.]:
            v=np.cosh(2*r)/2;c=np.sinh(2*r)/2
            Vw=np.diag(np.r_[np.full(W,v),np.full(N-W,.5),np.full(W,v),np.full(N-W,.5)])
            Vr=v*np.eye(2*W)
            C=np.zeros((2*W,2*N))
            C[:W,:W]=c*np.eye(W);C[W:,N:N+W]=-c*np.eye(W)
            for z in range(12):
                u=rng.normal(size=2*N);u/=np.linalg.norm(u)
                f=np.sum(u[:W]**2)+np.sum(u[N:N+W]**2)
                a=u@Vw@u;d=C@u
                cond=Vr-np.outer(d,d)/a
                actual=W*bits(v)-sum(bits(nu) for nu in syms(cond))
                exact=loss(f,r)
                err=max(err,abs(actual-exact))
                assert abs(actual-exact)<1e-10
                results.append(dict(N=N,W=W,r=r,f=f,loss_bits=actual))
    f_matches={str(y):float(brentq(lambda f:loss(f,1)-y,0,1)) for y in [.07,.08,.09]}
    return dict(cases=len(results),max_entropy_formula_residual=err,examples=results[:5],fraction_matching_illustrative_loss_r1=f_matches,one_probe_entanglement_bits=bits(np.cosh(2)/2))
if __name__=='__main__':
    arr=[]
    for n in [7,15,31]:
        for mu in [.2,.7,1.4]:
            arr.append(finite(cycle_graph(n),mu,1.1,.8,'cycle'))
    for n in [3,5,7]:
        arr.append(finite(grid_graph(n),.35,1.2,.6,'square_torus'))
    ch=[chain(mu,1.1,.8,[1,4,16,64,256,1024,4096]) for mu in [.2,.7,1.4]]
    print(json.dumps(dict(finite=arr,infinite_chain=ch,witness_loss=witnesses(),claims='conditional harmonic comparator; no native gravity or creation law derived'),indent=2))
