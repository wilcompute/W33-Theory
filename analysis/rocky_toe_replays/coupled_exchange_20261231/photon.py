"""Coherent cubic-lift phase erasure and exact periodic Berry metric bound."""
import numpy as np,json,sympy as sp
TAU=2*np.pi
def curl(a):
 return np.stack([np.roll(a[k],-1,axis=j)-a[k]-np.roll(a[j],-1,axis=k)+a[j] for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]])
def adj(b):
 return np.stack([np.roll(b[j],1,axis=k)-b[j]-np.roll(b[k],1,axis=j)+b[k] for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]])
def grad(phi):return np.stack([np.roll(phi,-1,axis=j)-phi for j in range(3)])
def invlap(a):
 L=a.shape[-1];q=np.abs(np.exp(TAU*1j*np.fft.fftfreq(L))-1)**2
 lam=q[:,None,None]+q[None,:,None]+q[None,None,:];lam[0,0,0]=1
 return np.fft.ifftn(np.fft.fftn(a,axes=(1,2,3))/lam,axes=(1,2,3))
def potential(y):return invlap(adj(y)).real
def dualpot(y):return invlap(curl(y))
def probe(L):
 f=np.zeros((3,L,L,L));f[1]=np.cos(TAU*np.arange(L)/L)[:,None,None];return f/np.linalg.norm(f)
def weights(x):
 p=np.stack([(1-x)**3,4-6*x*x+3*x**3,1+3*x+3*x*x-3*x**3,x**3])/6
 dp=np.stack([-3*(1-x)**2,-12*x+9*x*x,3+6*x-9*x*x,3*x*x])/6
 return p,dp
def char(t,theta):
 x=t%1;n=np.arange(-1,3).reshape((4,)+(1,)*x.ndim);p,dp=weights(x);phase=np.exp(1j*theta*(n-x));chi=(p*phase).sum(axis=0)
 dchi=(dp*phase).sum(axis=0)-1j*theta*chi
 return chi,dchi
t=sp.symbols('t');w=[(1-t)**3/6,(4-6*t*t+3*t**3)/6,(1+3*t+3*t*t-3*t**3)/6,t**3/6]
assert sp.simplify(sum(w)-1)==0
assert sp.simplify(sum(n*p for n,p in zip(range(-1,3),w))-t)==0
assert sp.simplify(sum((n-t)**2*p for n,p in zip(range(-1,3),w))-sp.Rational(1,3))==0
x=np.linspace(0,1,10001);p,dp=weights(x);out=np.divide(dp*dp,4*p,out=np.zeros_like(dp),where=p>1e-16).sum(axis=0)
assert np.max(out)<41/24
rng=np.random.default_rng(10398)
maxrat=[0.,0.,0.]
for angle in np.linspace(.001,.5,50):
 ch,dch=char(x,angle)
 for i,val in enumerate([np.max(abs(ch-1))/(angle**2/6),np.max(abs(ch.imag))/(angle**3/9),np.max(abs(dch))/(4*angle**3)]):
  maxrat[i]=max(maxrat[i],float(val));assert val<1+1e-5

def overlap(A,f,phis):
 B=curl(A);a=potential(np.sin(B));theta=TAU*f
 z=[];dz=[]
 for phi in phis:
  ch,dch=char((a-A-grad(phi))/TAU,theta)
  val=np.exp(np.log(ch).sum());r=dch/ch
  zz=(adj(np.cos(B)*dualpot(r))-r)/TAU
  z.append(val);dz.append(val*zz)
 val=np.mean(z);dl=np.mean(dz,axis=0)/val
 return val,dl
tests=[]
for L in [8,16,32,64]:
 A=rng.normal(0,.4,(3,L,L,L));f=probe(L);phis=rng.uniform(-np.pi,np.pi,(2,L,L,L));val,dl=overlap(A,f,phis)
 rec=dict(L=L,phase_correction=float(np.angle(val)),magnitude=float(abs(val)),gradient_correction=float(np.linalg.norm(dl.imag)),
  gradient_scaled=float(np.linalg.norm(dl.imag)*L**2),max_theta=float(TAU*np.max(abs(f))),berry_Haar_cost=float(np.sum(abs(f)*(1-abs(f)))))
 g=adj(np.cos(curl(A))*dualpot(f)).real
 rec.update(mean_phase_grad=float(np.linalg.norm(g)),full_phase_grad=float(np.linalg.norm(g+dl.imag)),
  mean_directional=float(np.sum(g*f)),full_directional=float(np.sum((g+dl.imag)*f)))
 if L<=16:
  v=rng.normal(size=f.shape);v/=np.linalg.norm(v);h=1e-5
  vp,_=overlap(A+h*v,f,phis);vm,_=overlap(A-h*v,f,phis);err=abs(np.angle(vp/vm)/(2*h)-np.sum(dl.imag*v))
  assert err<1e-7;rec['finite_difference_error']=float(err)
  aa=A.copy();aa[2,0,0,0]+=TAU;v0,_=overlap(aa,f,phis)
  assert abs(v0-val)<1e-12;rec['periodicity_error']=float(abs(v0-val))
 tests.append(rec)
# finite-circle Berry optimality: exact two-harmonic vectors; general random finite Fourier
# normalized periodic states with constant connection from mutually orthogonal frequencies.
rows=[]
for a in [-2.75,-.9,-.13,0.,.01,.3,.7,1.3,4.6]:
 lo=np.floor(a);u=a-lo
 m=np.array([lo,lo+1]);p=np.array([1-u,u]);B=float(p@m);G=float(p@(m*m)-B*B)
 assert abs(B-a)<1e-13 and abs(G-u*(1-u))<1e-12
 rows.append(dict(berry=a,metric=G))
for i in range(100):
 m=np.arange(-5,6);p=rng.random(11);p/=p.sum();a=p@m;g=p@(m*m)-a*a;u=a%1
 assert g>=u*(1-u)-1e-12
print(json.dumps(dict(spline_exact_identities=3,sqrt_amplitude_metric_max=float(max(out)),bound=41/24,
 characteristic_bound_ratios=maxrat,phase_trials=tests,berry_saturation=rows,random_fourier_tests=100),indent=2))
