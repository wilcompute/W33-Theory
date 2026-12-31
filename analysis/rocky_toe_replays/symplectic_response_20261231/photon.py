"""Doob diffusion displacement spectral certificate; actual one-plaquette rotor comparator."""
import numpy as np,json
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.special import expm1
rng=np.random.default_rng(131591)
def F(x):
 x=np.asarray(x,dtype=float);return np.where(x<1e-5,x/2-x*x/6+x**3/24,1+np.divide(expm1(-x),x,out=np.full_like(x,-1),where=x!=0))
def lower(d,t,M):
 if d<=0:return 0.
 h=lambda S:S*F(t*np.sqrt(M/S))-d
 assert h(1)>-1e-9
 return brentq(h,1e-16,1+1e-9)
rows=[];U=1.
# square cycle effective Hamiltonian H=2U n²+K(1-cos theta)
n=np.arange(-30,31);j=len(n)
for K in [.2,2.,10.]:
 H=np.diag(2*U*n*n+K)-K/2*(np.eye(j,k=1)+np.eye(j,k=-1))
 z,P=eigh(H);g=P[:,0];g*=np.sign(g[len(n)//2]);omega=z[1:]-z[0];en=P[:,1:].T@(2*n*g);w=en**2;nu=2*U*w/omega;S=nu.sum()
 theta=np.linspace(-np.pi,np.pi,8192,endpoint=False);Z=np.exp(1j*theta[:,None]*n)
 psi=(Z@g).real;dp=(Z@(1j*n*g)).real;rho=psi**2;c=np.mean(rho*np.cos(theta));assert abs(np.mean(rho)-1)<1e-12
 M=4*U*K*c;assert abs(nu@(omega**2)-M)<1e-8
 dclosed=1./(np.mean(rho)*np.mean(1/rho));assert abs(dclosed-(1-S))<1e-9
 # finite difference characteristic <Omega, exp(-t(H(s)-E0)) Omega> vs exact spectral
 checks=[]
 def characteristic(s,t):
  Hs=H+np.diag(-2*U*s*n+U*s*s/2);zz,PP=eigh(Hs);return np.sum((PP.T@g)**2*np.exp(-t*(zz-z[0])))
 for t in [.05,.2,1.,2.,4.]:
  d=nu@F(t*omega);var=U*t*(1-d);e=.0003
  check=(2-characteristic(e,t)-characteristic(-e,t))/e**2
  Smin=lower(d,t,M);assert abs(var-check)<6e-6 and Smin<=S+1e-10
  checks.append(dict(t=t,deficit=float(d),variance=float(var),characteristic_fd=float(check),Smin=Smin))
 # independent stationary ground drift simulation on covering theta; displacement f·X=Delta theta/2.
 N=18000;dt=.002;counts=np.cumsum(rho/rho.sum());theta0=theta[np.searchsorted(counts,rng.random(N))]
 th=theta0.copy();drift=4*U*dp/psi
 samples=[]
 for i in range(1000):
  x=(th+np.pi)/(2*np.pi)*len(theta);k=np.floor(x).astype(np.int64);a=x-k;k%=len(theta)
  b=(1-a)*drift[k]+a*drift[(k+1)%len(theta)]
  th+=dt*b+np.sqrt(4*U*dt)*rng.standard_normal(N)
  if i+1 in [100,500,1000]:
   t=(i+1)*dt;X=(th-theta0)/2;var_mc=np.mean(X*X);var=U*t*(1-nu@F(t*omega));se=np.std(X*X)/np.sqrt(N)
   assert abs(var_mc-var)<7*se+.008
   samples.append(dict(t=t,variance_MC=float(var_mc),variance_exact=float(var),MC_standard_error=float(se)))
 rows.append(dict(K=K,c=float(c),susceptibility_mass=float(S),diffusion_fraction=float(dclosed),tests=checks,samples=samples))
# acoustic, gapped and mixed spectral measures obey normalized Ward second moment lambda
controls=[]
for L in [16,64,256,1024]:
 lam=4*np.sin(np.pi/L)**2
 for name,S in [('acoustic',.8),('gapped',lam/4)]:
  om=np.sqrt(lam/S);t=1./np.sqrt(lam);d=S*F(t*om);bound=lower(d,t,lam)
  assert abs(bound-S)<1e-9
  assert 0<=d<=S
  controls.append(dict(L=L,case=name,lambda_=lam,frequency=float(om),deficit=float(d),sharp_lower=bound))
 # two branch with same Ward second moment and one acoustic component
 S=np.array([.5,lam/8]);om=np.array([np.sqrt(lam),2.]);t=1/np.sqrt(lam)
 assert abs(S@(om**2)-lam)<1e-14
 d=S@F(t*om);R=3.;soft=np.sum(S[om<=R*np.sqrt(lam)]);lb=max(0.,(d-1/R**2)/F(R))
 assert lb<=soft+1e-12
 controls.append(dict(L=L,case='mixed',deficit=float(d),mass=float(S.sum()),low_mass=float(soft),low_mass_bound=float(lb)))
print(json.dumps(dict(rotor=rows,scaling_controls=controls),indent=2))
