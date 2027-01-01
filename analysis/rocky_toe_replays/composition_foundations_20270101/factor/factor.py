"""Exchange-invisible subsystem phases, a transverse anchor, and its quantitative conditioning."""
import itertools as it,math,json
from pathlib import Path
import numpy as np
rng=np.random.default_rng(314159)
def hist(x,d):return tuple(x.count(k) for k in range(d))
def connected_hist(n,d):
 H=sorted({hist(x,d) for x in it.product(range(d),repeat=n)})
 idx={h:i for i,h in enumerate(H)};adj=[set() for h in H]
 for i,h in enumerate(H):
  for k in range(d):
   if h[k]:
    g=list(h);g[k]-=1;g[(k+1)%d]+=1;j=idx[tuple(g)];adj[i].add(j);adj[j].add(i)
 seen={0};stack=[0]
 while stack:
  for j in adj[stack.pop()]-seen:seen.add(j);stack.append(j)
 assert len(seen)==len(H)==math.comb(n+d-1,d-1)
 return len(H)
def case(n,d):
 X=np.array(list(it.product(range(d),repeat=n)),dtype=np.int64);N=len(X);powers=d**np.arange(n-1,-1,-1)
 phase=((X.sum(1)**2-(X*X).sum(1))//2)%d
 w=np.exp(2j*np.pi*phase/d)
 sw=[];checks=0
 for i,j in it.combinations(range(n),2):
  xx=X.copy();xx[:,[i,j]]=xx[:,[j,i]];P=xx@powers
  assert np.array_equal(phase[P],phase);sw.append(P);checks+=N
 # exact monomial local shift dressing by other-site Z's, and support each other site
 support=[]
 for i in range(n):
  xx=X.copy();xx[:,i]=(xx[:,i]+1)%d;P=xx@powers
  diff=(phase[P]-phase)%d;assert np.array_equal(diff,(X.sum(1)-X[:,i])%d)
  dep=[]
  for j in range(n):
   yy=X.copy();yy[:,j]=(yy[:,j]+1)%d;dep.append(bool(np.any(diff[yy@powers]!=diff)))
  assert dep==[i!=j for j in range(n)];support.append(n)
 # arbitrary coherent exchange histories commute, not just classical moves
 err=0.
 for k in range(12):
  z=rng.normal(size=N)+1j*rng.normal(size=N);z/=np.linalg.norm(z)
  a=z.copy();b=w*z
  for _ in range(10):
   P=sw[int(rng.integers(len(sw)))];t=rng.uniform(-2,2)
   a=np.cos(t)*a-1j*np.sin(t)*a[P];b=np.cos(t)*b-1j*np.sin(t)*b[P]
  err=max(err,float(np.max(abs(b-w*a))))
 assert err<1e-12
 # same blank and diagonal population; relative to other marked algebra, uniform product becomes complete graph state
 sch=[]
 for k in range(1,n):
  s=np.linalg.svd((w/np.sqrt(N)).reshape(d**k,d**(n-k)),compute_uv=False)
  assert np.max(abs(s[:d]-1/np.sqrt(d)))<1e-12 and np.max(s[d:],initial=0)<1e-12
  sch.append([k,int(np.sum(s>1e-10))])
 H=connected_hist(n,d)
 return dict(n=n,d=d,histograms=H,invisible_relative_phase_dimension=H-1,nonproduct_phase_dimension=H-d,
  swap_basis_checks=checks,coherent_word_checks=12,coherent_word_residual=err,shift_support=support,bipartition_schmidt_ranks=sch)
# exact scalar phase twist; no exponentially large matrix needed
def quadratic(n,a=math.pi):
 # w=e^{i a(N-n/2)^2/n}. Expectation via stable central binomial PMF.
 k=np.arange(n+1);logp=np.array([math.lgamma(n+1)-math.lgamma(int(j)+1)-math.lgamma(n-int(j)+1)-n*math.log(2) for j in k]);p=np.exp(logp);p/=p.sum()
 w=np.exp(1j*a*(k-n/2)**2/n);mean=p@w
 hs2=2*(-math.expm1((n-1)*math.log(math.cos(a/n)))) if n>2 else 2*(1-math.cos(a/n)**(n-1))
 delta=a*(2*np.arange(n)-n+1)/n;op=float(np.max(abs(np.exp(1j*delta)-1)))
 variance=1-abs(mean)**2;bound=4*variance/n
 # Exact normalized HS Poincare lower bound, and worst-case reference probe distance
 assert hs2+1e-12>=bound
 diameter=float(np.max(abs(np.exp(1j*delta[:,None])-np.exp(1j*delta[None,:])))) if n<=512 else 2*math.cos(a/(2*n))
 return dict(n=n,global_phase_distance=float(math.sqrt(2-2*abs(mean))),variance=float(variance),anchor_hs=float(math.sqrt(hs2)),
    anchor_operator_norm=op,anchor_hs_lower_bound=float(math.sqrt(bound)),conditional_local_operator_distance_lower=diameter/2)
def composition_purity(n,k,a=math.pi):
 # Remove phases local to the two blocks; cross-phase alone changes their entanglement.
 j=np.arange(2*k+1);logp=np.array([math.lgamma(2*k+1)-math.lgamma(int(t)+1)-math.lgamma(2*k-int(t)+1)-2*k*math.log(2) for t in j]);p=np.exp(logp);p/=p.sum()
 z=np.cos(a*(j-k)/n)
 purity=float(p@(z**(2*(n-k))))
 return purity
def main():
 rows=[case(n,d) for d,nmax in [(2,8),(3,6),(4,4),(5,4)] for n in range(2,nmax+1)]
 quad=[quadratic(n) for n in [8,16,32,64,128,256,512,1024,4096,16384]]
 clt=(1+math.pi**2/4)**(-.25)
 assert abs(quad[-1]['global_phase_distance']-math.sqrt(2-2*clt))<1e-3
 assert quad[-1]['anchor_hs']<.03 and quad[-1]['anchor_operator_norm']>1.99
 comp=[dict(n=n,one_site_purity=composition_purity(n,1),balanced_purity=composition_purity(n,n//2)) for n in [8,16,32,64,128,256,1024,4096,16384]]
 assert abs(comp[-1]['balanced_purity']-clt**2)<1e-3 and comp[-1]['one_site_purity']>.999
 # Independent small-dimensional partial trace of the full collective twist.
 for n in [4,6,8]:
  x=np.array(list(it.product(range(2),repeat=n)));w=np.exp(1j*math.pi*(x.sum(1)-n/2)**2/n)/np.sqrt(2**n)
  for k in range(1,n):
   a=w.reshape(2**k,2**(n-k));rho=a@a.conj().T
   assert abs(np.trace(rho@rho).real-composition_purity(n,k))<1e-12
 out=dict(exact_phase_controls=rows,quadratic_twist=quad,composition_purity=comp,gaussian_limit_balanced_purity=clt**2,gaussian_limit_global_phase_distance=math.sqrt(2-2*clt),count=sum(r['swap_basis_checks'] for r in rows))
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()
