import numpy as np,json
from scipy.special import eval_legendre
from math import sqrt
rng=np.random.default_rng(84671)
def boost(v,b):
    b=np.asarray(b); bb=b@b;g=1/np.sqrt(1-bb);p=v[...,1:];E=v[...,0];bp=p@b
    return np.concatenate([(g*(E+bp))[...,None],p+(((g-1)*bp/bb+g*E)[...,None])*b],axis=-1)
def shell(m1,m2,M):
    E1=(M*M+m1*m1-m2*m2)/(2*M);k=np.sqrt(max(0,E1*E1-m1*m1))
    return E1,M-E1,k
def norms(p):return p[...,0]**2-np.sum(p[...,1:]**2,axis=-1)
def directions(N):
    x=rng.normal(size=(N,3));return x/np.linalg.norm(x,axis=1)[:,None]
def scatter(n,mu):
    a=directions(len(n));a-=np.sum(a*n,axis=1)[:,None]*n;a/=np.linalg.norm(a,axis=1)[:,None]
    return mu[:,None]*n+np.sqrt(1-mu*mu)[:,None]*a
shells=[]
for m1,m2,M,b in [(1,2,4,[.4,.2,0]),(0,1,2,[.7,0,.1]),(.01,.1,.3,[.8,.3,.1]),(3,3,10,[.1,.1,.6])]:
    E1,E2,k=shell(m1,m2,M);n=directions(10000)
    p=boost(np.c_[np.full(len(n),E1),k*n],b);q=boost(np.c_[np.full(len(n),E2),-k*n],b)
    P=boost(np.array([M,0,0,0]),b)
    res=max(np.max(abs(p+q-P)),np.max(abs(norms(p)-m1*m1)),np.max(abs(norms(q)-m2*m2)))
    assert res<1e-11
    e=p[:,0];g=P[0]/M; beta=np.linalg.norm(b);lo=g*(E1-beta*k);hi=g*(E1+beta*k)
    assert e.min()>=lo-1e-12 and e.max()<=hi+1e-12
    assert abs(e.mean()-g*E1)<6*e.std()/sqrt(len(e))
    shells.append({'m1':m1,'m2':m2,'M':M,'residual':float(res),'energy_bounds':[lo,hi],'mean':float(e.mean()),'exact_mean':g*E1})
# Angular laws with identical first two Legendre moments but differing P3/P4.
# Legendre density f(mu)=(1+alpha P3(mu))/2, alpha=.8; uniform comparator.
grid=np.linspace(-1,1,200001)
from scipy.integrate import trapezoid
laws=[]
for alpha in (0,.8,-.8):
  density=(1+alpha*eval_legendre(3,grid))/2
  moments=[trapezoid(density*eval_legendre(l,grid),grid) for l in range(5)]
  assert abs(moments[1])<1e-8 and abs(moments[2])<1e-8 and abs(moments[3]-alpha/7)<1e-8
  laws.append({'alpha':alpha,'multipliers':moments})
# Constant cone: exact first two recoil moments as functions of collision count.
N=120000;n=np.tile([0.,0,1.],(N,1));mu=.6;m1,m2,M=0,1,2;E1,E2,k=shell(m1,m2,M);b=np.array([0,0,.7]);g=1/sqrt(1-b@b)
recoil=[]
for j in range(1,13):
    n=scatter(n,np.full(N,mu))
    p=boost(np.c_[np.full(N,E1),k*n],b);q=boost(np.c_[np.full(N,E2),-k*n],b)
    E=p[:,0];expected=g*(E1+.7*k*mu**j)
    expected2=g*g*(E1*E1+2*E1*.7*k*mu**j+(.7*k)**2*(1+2*eval_legendre(2,mu)**j)/3)
    assert abs(E.mean()-expected)<6*E.std()/sqrt(N)+1e-12
    assert abs(np.mean(E**2)-expected2)<6*np.std(E**2)/sqrt(N)+1e-12
    assert np.max(abs(p+q-np.array([g*M,0,0,g*.7*M])))<1e-11
    recoil.append({'count':j,'mean':float(E.mean()),'mean_exact':expected,'variance':float(E.var()),'variance_exact':expected2-expected**2})
# Compton exact identity from arbitrary CM outgoing angles for fresh rest target.
E=2.;m=1.;hist=[]
for j in range(10):
    M=sqrt(m*m+2*m*E);e,_,k=shell(0,m,M);beta=E/(E+m);nn=directions(1)
    p=boost(np.c_[[e],k*nn],[0,0,beta])[0];q=np.array([E+m,0,0,E])-p
    cosine=p[3]/p[0];res=abs(1/p[0]-1/E-(1-cosine)/m)
    assert res<1e-11 and abs(norms(q)-m*m)<1e-11
    hist.append({'E_before':E,'E_after':float(p[0]),'cosine':float(cosine),'reciprocal_residual':float(res)});E=float(p[0])
assert (1/E-1/2)<=20/m+1e-12
# Poissonized Markov chain on sampled spherical-harmonic modes; null-event gauge.
from scipy.linalg import expm
K=np.array([[.2,.5,.3],[.5,.3,.2],[.3,.2,.5]])
poisson=[]
for r in (.05,.1,.3,.7,1):
 for time in (.1,1,5):
    a=expm(time*(K-np.eye(3)));K2=(1-r)*np.eye(3)+r*K
    b=expm(time/r*(K2-np.eye(3)))
    assert np.max(abs(a-b))<1e-12
    poisson.append({'visible_fraction':r,'time':time,'nominal_event_mean':time/r,'residual':float(np.max(abs(a-b)))})
print(json.dumps({'mass_shells':shells,'angular_laws':laws,'recoil':recoil,'fresh_target_compton':hist,'poisson_null_event_equivalence':poisson},indent=2))
