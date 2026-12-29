"""Count-only half powers: exact expectation, boundary bias and randomized exposure repair.
Replay: python poisson_fractional.py. Uses numpy/scipy/mpmath.
"""
import json,math
import numpy as np
import mpmath as mp
from scipy.special import gammaln,rgamma,jv
from scipy.integrate import quad
mp.mp.dps=70
# Exact identity for noninteger positive s: E N!/Gamma(N+1-s)=V^s(1-Gamma(-s,V)/Gamma(-s)).
def expectation(s,v):
 return mp.exp(-v)*mp.nsum(lambda k:v**k/mp.gamma(k+1-s),[0,mp.inf])
def gamma_target(s,v):
 return v**s*(1-mp.gammainc(-s,v,mp.inf)/mp.gamma(-s))
rows=[]
for s in [.25,.5,.75,1.5,2.5,3.5]:
 for v in [.001,.01,.1,1.,2.,5.,10.,25.,50.]:
  v=mp.mpf(v);ss=mp.mpf(s);a=expectation(ss,v);b=gamma_target(ss,v)
  assert abs(a-b)<mp.mpf('1e-53')*max(1,abs(b))
  err=abs(a-v**ss)
  bound=mp.exp(-v)/(v*abs(mp.gamma(-ss))) # integral: t^-s-1 <=v^-s-1
  assert err<=bound*(1+mp.mpf('1e-50'))
  rows.append(dict(s=s,V=float(v),mean=float(a),target=float(v**ss),bias=float(a-v**ss),bound=float(bound)))
# integer falling factorials verified via exact rational coefficient identity up to degree 80.
for s in range(1,9):
 for n in range(81):
  target=math.prod(range(n-s+1,n+1)) if n>=s else 0
  fact=math.factorial(n)//math.factorial(n-s) if n>=s else 0
  assert fact==target
# Parallel m=5 Bessel interior response, in fixed density convention.
# sigma=tau²= sqrt(24/(pi rho))*sqrt(V); h = -m J1(m*tau)/(4*pi*tau)+m²/(8*pi).
m=5.;rho=3000*24/np.pi;c=np.sqrt(24/(np.pi*rho))
def coef(p): # p=k-1 in Pass13138 script
 k=p+1
 return (-m*m)**k*np.exp(-((2*(k+1)-1)*np.log(2)+np.log(np.pi)+gammaln(k+1)+gammaln(k)))
bessel=[]
for V in [.001,.01,.1,1,2,5,10,25,50,100,500,1000]:
 tau2=c*np.sqrt(V);tau=np.sqrt(tau2)
 exact=-m*jv(1,m*tau)/(4*np.pi*tau)+m*m/(8*np.pi)
 # compute error only for odd p; upper incomplete gamma direct positive integral
 corr=mp.mpf(0)
 for p in range(1,33,2):
  s=mp.mpf(p)/2
  corr+=mp.mpf(coef(p)*c**p)*(-mp.mpf(V)**s*mp.gammainc(-s,V,mp.inf)/mp.gamma(-s))
 approx=exact+float(corr)
 bessel.append(dict(V=V,tau=float(tau),exact=float(exact),expected_gamma_table=float(approx),bias=float(corr),relative_bias=float(corr/exact)))
# Exact randomized exposure repair for half-power.
# I=integral_0^infty (1-exp(-t))² / t^(3/2) dt= 2 sqrt(pi)(2-sqrt(2)).
I=2*np.sqrt(np.pi)*(2-np.sqrt(2))
assert abs(quad(lambda t:(-np.expm1(-t))**2/t**1.5,0,np.inf)[0]-I)<1e-8
# independent t0 ~ 1/(2 sqrt t), t1 ~2/t³, 0<t0<1<t1
# Y(t) = product of two independent nonempty Poisson(t V) indicators.
# estimate (2 + 2 Y0/t0 + .5 t1^1.5 (Y1-1))/I
# Mean total exposure =2*(1/3+2)=14/3, independent V.
# E[Y0]=q² and E[(Y1-1)²]=1-q².
rng=np.random.default_rng(13138)
M=500000
u=rng.random(M);t0=u*u
t1=(1-rng.random(M))**(-.5)
repair=[]; bessel_repair=[]
for V in [.01,.03,.1,.25,.5,1.,2.,5.,10.,25.]:
 def q(t):return -np.expm1(-t*V)
 def y1m(t):return 2*np.exp(-t*V)-np.exp(-2*t*V)
 a=quad(lambda t:q(t)**2/t**1.5,0,1,epsabs=1e-11)[0]
 b=-quad(lambda t:y1m(t)/t**1.5,1,np.inf,epsabs=1e-11)[0]
 a2=quad(lambda t:2*q(t)**2/t**2.5,0,1,epsabs=1e-10)[0]
 b2=.5*(2*np.exp(-V)/V-np.exp(-2*V)/(2*V))
 var=(a2-a*a+b2-b*b)/(I*I)
 exact=(2+a+b)/I
 assert abs(exact-np.sqrt(V))<1e-10
 # actual two independently sampled Poisson counts at both exposures:
 y0=(rng.poisson(t0*V)>0)&(rng.poisson(t0*V)>0)
 y1=(rng.poisson(t1*V)>0)&(rng.poisson(t1*V)>0)
 est=(2+2*y0/t0+.5*t1**1.5*(y1.astype(float)-1))/I
 mean=float(est.mean());se=np.sqrt(var/M)
 repair.append(dict(V=V,analytic_mean=exact,analytic_variance=var,mean=mean,SE=float(se),z=float((mean-exact)/se),exposure_mean=float(2*np.mean(t0+t1))))
 # Entire Bessel interior from two entire functions of V and a single independent half-power estimate.
 # Factorial sums stop naturally at k=N, no arbitrary cutoff in the definition.
 N=rng.poisson(V,M);A=np.zeros(M);B=np.zeros(M);fall=np.ones(M)
 for k in range(N.max()+1):
  if k>0:
   fall*=np.maximum(N-k+1,0)
   A+=coef(2*k)*c**(2*k)*fall
  B+=coef(2*k+1)*c**(2*k+1)*fall
 # SciPy exp(logcoef) becomes underflow at high terms, harmless numerical truncation.
 hhat=A+est*B
 tau=np.sqrt(c*np.sqrt(V));target=-m*jv(1,m*tau)/(4*np.pi*tau)+m*m/(8*np.pi)
 a_mean=sum(coef(2*k)*c**(2*k)*V**k for k in range(1,25))
 b_mean=sum(coef(2*k+1)*c**(2*k+1)*V**k for k in range(25))
 assert abs(a_mean+b_mean*np.sqrt(V)-target)<1e-12
 bessel_repair.append(dict(V=V,analytic_mean=a_mean+b_mean*np.sqrt(V),target=float(target),MC=float(hhat.mean()),MC_SE=float(hhat.std()/np.sqrt(M)),nmax=int(N.max())))
# Distributional small-density-scale expansion in sigma=c sqrt(V).
# Integral sigma^k times gamma bias for fractional V^s:
# -c^(k+1) Gamma((k+1)/2)/(2 (s+(k+1)/2) Gamma(-s)).
moments=[]
for s in [.25,.5,1.5,2.5,3.5]:
 for alpha in [.5,1.,1.5,2.,3.]:
  st,at=mp.mpf(s),mp.mpf(alpha)
  # integrate gamma upper via stable nested integral direct
  a=-mp.quad(lambda v:v**(at+st-1)*mp.gammainc(-st,v,mp.inf),[0,1,mp.inf])/mp.gamma(-st)
  b=-mp.gamma(at)/((at+st)*mp.gamma(-st))
  assert abs(a-b)<mp.mpf('1e-33');moments.append(dict(s=s,alpha=alpha,integral=float(a)))
# Smooth test e^-sigma, leading contact coefficient a1*c²/4.
# For numerical quadrature use scaled variable x=sqrt(V).
# For s=(p/2)>0, V^s Gamma(-s,V)=integral_1^inf u^(-s-1) exp(-V*u) du.
# Compute with scipy generalized exp integral via incomplete gamma recurrence.
from scipy.special import gammaincc,gamma
def upper_negative_half(s,V):
 a=-s; n=int(math.ceil(s)); ap=a+n; out=gammaincc(ap,V)*gamma(ap)
 for _ in range(n):
  ap-=1;out=(out-np.exp(ap*np.log(V)-V))/ap
 return out
contact=[]
for cc in [.15,.08,.04,.02,.01,.005]:
 total=0.
 for pp in range(1,12,2):
  ss=pp/2
  def integrand(x):
   v=x*x
   d=-v**ss*upper_negative_half(ss,v)*rgamma(-ss)
   return d*np.exp(-cc*x)
  z=quad(integrand,0,15,epsabs=1e-10,limit=100)[0]
  total+=coef(pp)*cc**(pp+1)*z
 contact.append(dict(c=cc,integrated_bias=total,leading=coef(1)*cc**2/4,ratio=total/(coef(1)*cc**2/4)))
# Finite budget of exposure controls: Fisher lower bound Var[unbiased sqrt V]>=1/(4B)
# For one count, variance bound vs gamma table. Numerical estimator comparison is not a lower-bound certificate near V=0.
print(json.dumps(dict(fractional_identity_checks=len(rows),integer_factorial_checks=8*81,identity=rows,parallel_bessel=bessel,repair_I=float(I),repair_expected_exposure=14/3,repair_trajectories=M*len(repair),repair=repair,bessel_repair=bessel_repair,integer_block_expected_opportunities=2*(2+math.pi**2/6)+1,moments=moments,contact=contact),indent=2))
