"""Wedge relative-entropy spectroscopy of physical stress and invariant energy (conditional BW)."""
import numpy as np,json
from scipy.integrate import quad
from scipy.special import erfc
from math import sqrt,pi
# Massive-free-field wedge formula gives R(a)/(2pi)=∫_a∞(x-a) e(x) dx.
# Analytic coherent massless 1+1 chiral pulse derivatives f'(u), g'(v); zero net derivative.
def deriv(x,amp,center,width):return -amp*(x-center)/width**2*np.exp(-.5*((x-center)/width)**2)
def obs_density(s,x0,t0,eta,R,L):
 # u=t-x, v=t+x, on Σ_eta(s); T_uu physical energy in boosted local frame.
 u=t0-x0-np.exp(-eta)*s;v=t0+x0+np.exp(eta)*s
 return np.exp(-2*eta)*deriv(u,*R)**2+np.exp(2*eta)*deriv(v,*L)**2
def wedge(a,x0,t0,eta,R,L):
 return quad(lambda s:(s-a)*obs_density(s,x0,t0,eta,R,L),a,max(50.,a+50),points=np.arange(a+1,max(50.,a+50),2),epsabs=3e-12,epsrel=3e-12,limit=200)[0]
R=(1.2,-.4,.7);L=(.8,.7,1.1);cases=[];mx=0
for eta in [-.7,-.3,0,.35,.7]:
 for x0,t0,a in [(0,0,0),(.3,-.4,.6),(-.8,.5,-.7),(1,.2,1.1)]:
  h=1e-4;num=(wedge(a+h,x0,t0,eta,R,L)-2*wedge(a,x0,t0,eta,R,L)+wedge(a-h,x0,t0,eta,R,L))/h**2
  true=obs_density(a,x0,t0,eta,R,L);err=abs(num-true);assert err<2e-6;mx=max(mx,err)
  cases.append(dict(eta=eta,a=a,recovered=float(num),expected=float(true),error=float(err)))
# Recover total energy/momentum from asymptotic relative-entropy slopes (∫ density).
# E_lab=E_R+E_L; P_lab=E_R-E_L, boosted energy E_eta=cosh eta E−sinh eta P.
def total(p):a,_,w=p;return a*a*sqrt(pi)/(2*w)
mass=[]
for rr,ll in [(R,L),(R,(0.,.7,1.1)),((sqrt(.5),0,1.),(sqrt(.5),0,1.)),((1.,0,1.),(0.,0,1.))]:
 integrals=[]
 for eta in [0.,.5,-.5]:
  # far translated wedge slope using centered difference; choose cut far beyond pulses.
  a=-32.;h=.001
  slope=-(wedge(a+h,0,0,eta,rr,ll)-wedge(a-h,0,0,eta,rr,ll))/(2*h)
  integrals.append(slope)
 E=integrals[0];P=(integrals[2]-integrals[1])/(2*np.sinh(.5))
 et=total(rr)+total(ll);pt=total(rr)-total(ll)
 assert abs(E-et)<1e-8 and abs(P-pt)<1e-8
 mass.append(dict(total_energy=float(E),momentum=float(P),mass_squared=float(E*E-P*P),expected_mass_squared=float(et*et-pt*pt)))
# Complete algebraic stress reconstruction at a spacetime point from ten timelike probes.
rng=np.random.default_rng(1211);stats=[]
for v in [.15,.3,.5,.8,.95]:
 gam=1/sqrt(1-v*v)
 e=np.eye(3)
 us=[np.r_[1.,np.zeros(3)]]
 for i in range(3):
  for sign in [-1,1]:us.append(gam*np.r_[1.,sign*v*e[i]])
 for i,j in [(0,1),(0,2),(1,2)]:us.append(gam*np.r_[1.,v*(e[i]+e[j])/sqrt(2)])
 sym=[(i,j) for i in range(4) for j in range(i,4)]
 A=np.array([[u[i]*u[j]*(1 if i==j else 2)/u[0]**2 for i,j in sym] for u in us])
 assert np.linalg.matrix_rank(A)==10
 err=0.
 for _ in range(40):
  # arbitrary local symmetric tensor stress (algebra test, not every tensor physical).
  T=rng.normal(size=(4,4));T=(T+T.T)/2
  Y=np.array([u@T@u/u[0]**2 for u in us]);z=np.linalg.solve(A,Y)
  err=max(err,max(abs(z[i]-T[a,b]) for i,(a,b) in enumerate(sym)))
 assert err<1e-12
 stats.append(dict(v=v,condition=float(np.linalg.cond(A)),max_error=float(err)))
# Fourier-slice identity for Gaussian density e(x)=E (2pi)^(-3/2)|Σ|^(-1/2)
# exp(-1/2(x−μ)^TΣ^-1(x−μ)): planar marginal reconstructed by second wedge derivative,
# 1D Fourier transform equals full spatial Fourier slice. Test anisotropic translated density.
from scipy.stats import norm
E=2.3;mu=np.array([.6,-.4,.8]);S=np.array([[.8,.16,-.1],[.16,1.1,.2],[-.1,.2,.6]])
rad=[]
for j in range(40):
 n=rng.normal(size=3);n/=np.linalg.norm(n);m=n@mu;sd=sqrt(n@S@n)
 a=rng.uniform(-2,2);q=rng.uniform(-3,3)
 # closed expression for wedge moment of one-dimensional projected Gaussian.
 def w(x):r=(x-m)/sd;return E*(sd*norm.pdf(r)+(m-x)*norm.sf(r))
 h=1e-4;d2=(w(a+h)-2*w(a)+w(a-h))/h**2;truth=E*norm.pdf((a-m)/sd)/sd
 cc=quad(lambda s: E*norm.pdf((s-m)/sd)/sd*np.cos(q*s),-np.inf,np.inf,epsabs=1e-11)[0]
 ss=quad(lambda s:-E*norm.pdf((s-m)/sd)/sd*np.sin(q*s),-np.inf,np.inf,epsabs=1e-11)[0]
 exp=E*np.exp(-1j*q*m-q*q*sd*sd/2)
 assert abs((cc+1j*ss)-exp)<1e-10 and abs(d2-truth)<1e-6
 rad.append(dict(plane_error=float(abs(d2-truth)),slice_error=float(abs((cc+1j*ss)-exp))))
print(json.dumps(dict(wedge_controls=cases,max_wedge_error=float(mx),mass_controls=mass,tensor_controls=stats,radon_controls=len(rad),max_radon_slice_error=max(r['slice_error'] for r in rad),max_plane_error=max(r['plane_error'] for r in rad)),indent=2))
