"""Exact finite-lattice discrete-Gaussian polarization bounds for constrained Villain."""
import itertools as it,json,math
from pathlib import Path
import numpy as np
from scipy.linalg import null_space
from scipy.special import logsumexp
ROOT=Path(__file__).parent

def cell(d,shape,periodic=False):
 coords=list(it.product(*[range(n) for n in shape]));ix={x:i for i,x in enumerate(coords)}
 def shift(x,a):
  y=list(x);y[a]+=1
  if periodic:y[a]%=shape[a]
  return tuple(y)
 E=[(x,a) for x in coords for a in range(d) if shift(x,a) in ix]
 idx={e:i for i,e in enumerate(E)}
 rows=[]
 for x in coords:
  for a,b in it.combinations(range(d),2):
   xa=shift(x,a);xb=shift(x,b)
   if xa not in ix or xb not in ix:continue
   l=[(x,a),(xa,b),(xb,a),(x,b)]
   if not all(t in idx for t in l):continue
   row=np.zeros(len(E))
   for t,s in zip(l,(1,1,-1,-1)):row[idx[t]]+=s
   rows.append(row)
 D=np.stack(rows);P=D@np.linalg.pinv(D.T@D)@D.T
 assert np.linalg.norm(P@P-P)<1e-9
 return D,(P+P.T)/2

def tail(mu,R,n):
 # Valid explicit omitted sum/moment bounds; S0,S2 include tail bounds.
 x=R+1
 ratio=math.exp(-mu*(2*x+1)/2)
 t0=2*math.exp(-mu*x*x/2)/(1-ratio)
 r2=ratio*((x+1)/x)**2;assert r2<1
 t2=2*x*x*math.exp(-mu*x*x/2)/(1-r2)
 s0=sum(math.exp(-mu*k*k/2) for k in range(-R,R+1))+t0
 s2=sum(k*k*math.exp(-mu*k*k/2) for k in range(-R,R+1))+t2
 return n*t0*s0**(n-1),n*(t2*s0**(n-1)+(n-1)*t0*s2*s0**(n-2))

def enumerate_case(P,beta,mu,Q,R,f):
 n=len(P);M=mu*np.eye(n)+Q*Q/beta*P
 # f is a 2-form probe; real response.
 q=Q/beta*(P@f)
 Z=0.;cov=np.zeros((n,n));num=0.;mgf=[]
 # chunk over prefix coordinates to avoid allocating all 6-dimensional vectors.
 base=np.array(list(it.product(range(-R,R+1),repeat=n-2)),float)
 for a,b in it.product(range(-R,R+1),repeat=2):
  arr=np.column_stack([np.full(len(base),a),np.full(len(base),b),base])
  w=np.exp(-.5*np.sum((arr@M)*arr,axis=1))
  Z+=float(w.sum());cov+=arr.T@(w[:,None]*arr);num+=float(np.dot(w,np.exp(-arr@q)))
 cov/=Z
 cf=P/beta-Q*Q/beta**2*(P@cov@P)
 c1=1/(beta+Q*Q/mu);c2=1/beta
 lower=np.linalg.eigvalsh(cf-c1*P);upper=np.linalg.eigvalsh(c2*P-cf)
 upper_cov=np.linalg.eigvalsh(np.linalg.inv(M)-cov)
 x=float(f@P@f);char=float(np.exp(-x/(2*beta))*num/Z)
 bounds=[math.exp(-x/(2*beta)),math.exp(-x*c1/2)]
 assert min(lower)>-1e-8 and min(upper)>-1e-8 and min(upper_cov)>-1e-8
 assert bounds[0]-1e-8<=char<=bounds[1]+1e-8
 eig=np.linalg.eigvalsh(cf);eig=eig[eig>1e-8]
 omitted,second=tail(mu,R,n)
 # truncated covariance error <= omitted second moment + omitted mass * ||C_trunc||
 err=second+omitted*np.linalg.norm(cov,2)
 return dict(beta=beta,mu=mu,charge=Q,plaquettes=n,rank=int(np.linalg.matrix_rank(P,tol=1e-8)),P_cutoff=R,partition=Z,tail_mass_bound=omitted,covariance_tail_norm_bound=float(err),field_covariance_eigenvalues=eig.tolist(),rigorous_covariance_bounds=[c1,c2],discrete_Gaussian_covariance_bound_min=float(min(upper_cov)),characteristic_probe=char,rigorous_characteristic_bounds=bounds)

def spectral_control(beta,mu,Q):
 # exact spectral-band constants and check pointwise kernel inequalities near boundaries
 c1=1/(beta+Q*Q/mu);c2=1/beta;alpha=math.sqrt(c1/(8*c2));M=math.sqrt(16*c2/c1)
 rows=[]
 for L in (32,64,128,256,512,1024):
  s=2*math.sin(math.pi/L)
  if M*s>2:continue
  a=2*math.asinh(alpha*s/2);b=2*math.asinh(M*s/2)
  # directional kernel ratio and maximum kernel
  omega1=2*math.asin(s/2);omegaM=2*math.asin(M*s/2)
  d=np.geomspace(max(s*1e-6,1e-15),M*s*10,1000)
  E=2*np.arcsinh(d/2)
  ratio1=d*d/(d*d+s*s);ratioM=d*d/(d*d+M*M*s*s)
  K1=2*d*np.sqrt(1+d*d/4)/(d*d+s*s)
  assert max(ratio1[d<=alpha*s],default=0)<=alpha**2+1e-12
  assert min(ratioM[d>=M*s],default=1)>=.5-1e-12
  assert max(K1[(d>=alpha*s)&(d<=M*s)],default=0)<=math.sqrt(2)/s+1e-9
  rows.append(dict(L=L,shat=s,band_energy_min=a,band_energy_max=b,spectral_weight_lower=c1*s/(4*math.sqrt(2)),spectral_weight_upper=c2*M*s/2))
 return dict(beta=beta,mu=mu,Q=Q,alpha=alpha,M=M,covariance_low=c1,covariance_high=c2,rows=rows)

if __name__=='__main__':
 g=np.random.default_rng(2027);results=[]
 for d,shape,per in ((2,(2,2),True),(3,(2,2,2),False)):
  D,P=cell(d,shape,per);f=g.normal(size=len(P));f=f/np.linalg.norm(f)*1.5
  for beta,mu,Q in ((1.2,1.5,1),(1.6,2.,2),(2.,1.2,1)):
   r=enumerate_case(P,beta,mu,Q,5,f);r.update(dimension=d,shape=shape,periodic=per);results.append(r);print(d,beta,r['field_covariance_eigenvalues'],r['characteristic_probe'],flush=True)
 out=dict(exact_discrete_sums=results,spectral_band_bounds=[spectral_control(*p) for p in ((1.2,1.5,1),(1.6,2,2),(2,1.2,1))])
 (ROOT/'villain.json').write_text(json.dumps(out,indent=2)+'\n')
