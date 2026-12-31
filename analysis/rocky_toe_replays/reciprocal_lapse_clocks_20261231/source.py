"""Local geometric-mean lapse, normalized SSH mass source, reciprocal scalar geometry."""
import json
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(1316602)

class Chain:
    def __init__(self,n,r,off=0):
        self.n=n;self.r=r;self.ids=np.arange(off,off+2*n)
        i,j=np.indices((n,n));self.M=np.where(i<=j,r**(i+n-1-j),0.)
        self.m0=r**n/np.linalg.svd(self.M,compute_uv=False)[0]
    def state(self,phi):
        pp=phi[self.ids];B=np.exp(-pp[1::2]/2);A=np.exp(-pp[::2]/2)
        M=B[:,None]*self.M*A[None,:]
        U,S,V=np.linalg.svd(M,full_matrices=False)
        p=np.empty(2*self.n);p[::2]=V[0]**2/2;p[1::2]=U[:,0]**2/2
        m=self.r**self.n/S[0]
        globalp=np.zeros_like(phi);globalp[self.ids]=p
        return m,globalp,float(S[1]/S[0]) if self.n>1 else 0.

lapse=[]
for n in (4,8,16,32,64,128):
    for r in (.3,.5,.7):
        c=Chain(n,r);phi=rng.uniform(-.2,.2,2*n)
        m,p,gap=c.state(phi)
        assert np.min(p)>=0 and abs(sum(p)-1)<1e-13
        assert np.exp(min(phi))*c.m0<=m<=np.exp(max(phi))*c.m0
        for k in (0,n,2*n-1):
            d=np.zeros(2*n);d[k]=1e-5
            fd=(np.log(c.state(phi+d)[0])-np.log(c.state(phi-d)[0]))/(2e-5)
            assert abs(fd-p[k])<1e-8
            lapse.append(dict(n=n,r=r,site=k,relative_response=float(p[k]),fd=float(fd),ratio=float(m/c.m0),inverse_second_ratio=gap))

def Kmat(L,kappa=.3):
    K=(2+kappa)*np.eye(L)
    for j in range(L-1):K[j,j+1]=K[j+1,j]=-1
    return K,np.linalg.inv(K)

def source(chains,phi,s=0):
    ms=[];p=np.zeros_like(phi)
    for c in chains:
        m,ps,_=c.state(phi);ms.append(m);p+=m*ps
    return np.exp(s)*sum(ms),np.exp(s)*p

def solve(chains,G,L,s=0):
    K,Ki=Kmat(L);m0,p0=source(chains,np.zeros(L),s);phi=np.zeros(L)
    for it in range(100):
        m,p=source(chains,phi,s)
        new=-G*Ki@p
        if np.max(abs(new-phi))<max(1e-16,G*m0*1e-12):phi=new;break
        phi=new
    m,p=source(chains,phi,s);E=m+phi@K@phi/(2*G)
    assert max(abs(K@phi+G*p))<1e-10
    assert max(phi)<=0 and max(abs(phi))<=G*m0*np.max(Ki)+1e-12
    return E,phi,m0,p0,Ki,m
binding=[]
for n in (4,8,16,32):
    c=Chain(n,.5);L=2*n
    for alpha in (.001,.01,.1):
        G=alpha/c.m0;E,phi,m0,p0,Ki,m=solve([c],G,L)
        leading=-G*p0@Ki@p0/2
        actual=E-m0
        fd=(solve([c],G,L,1e-4)[0]-solve([c],G,L,-1e-4)[0])/(2e-4)
        assert abs(fd-m)/m<1e-7
        binding.append(dict(n=n,alpha=alpha,m0=m0,binding_over_m0=float(actual/m0),leading_over_m0=float(leading/m0),ratio=float(actual/leading),max_phi=float(max(abs(phi))),integrated_mass_source=float(m),expected_source_mass=float(m),dressed_relative_lapse=float(m/E),dressed_derivative_fd=float(fd)))
pairs=[]
for d in (0,4,12,24):
    c1=Chain(5,.5,2);c2=Chain(7,.5,2+d);L=d+18;G=.05
    e1,_,m1,p1,Ki,_=solve([c1],G,L);e2,_,m2,p2,_,_=solve([c2],G,L);e12,_,_,_,_,_=solve([c1,c2],G,L)
    lead=-G*p1@Ki@p2;inter=e12-e1-e2
    pairs.append(dict(separation=d,m1=m1,m2=m2,interaction=float(inter),leading=float(lead),ratio=float(inter/lead) if abs(lead)>1e-13 else None))

# Actual conserved adiabatic matter + canonical scalar geometry Hamiltonian, one branch.
dyn=[]
for n in (4,8):
    c=Chain(n,.5);L=2*n;K,Ki=Kmat(L);G=.1/c.m0
    Eeq,eq,*_=solve([c],G,L);I=2/G
    phi0=np.zeros(L);pi0=np.zeros(L)
    def rhs(t,z):
        phi,pi=z.reshape(2,L);m,p=source([c],phi)
        return np.r_[pi/I,-K@phi/G-p]
    sol=solve_ivp(rhs,[0,20],np.r_[phi0,pi0],t_eval=np.linspace(0,20,101),rtol=2e-10,atol=1e-13,method='DOP853')
    En=[];mass=[];maxphi=[]
    for z in sol.y.T:
        phi,pi=z.reshape(2,L);m,p=source([c],phi)
        En.append(m+phi@K@phi/(2*G)+pi@pi/(2*I));mass.append(m);maxphi.append(max(abs(phi)))
    dyn.append(dict(n=n,relative_energy_drift=float(max(abs(np.array(En)-En[0]))/En[0]),mass_excursion_over_m0=float(np.ptp(mass)/c.m0),maximum_lapse=float(max(maxphi))))
print(json.dumps(dict(lapse=lapse,binding=binding,pairs=pairs,dynamics=dyn),indent=2))
