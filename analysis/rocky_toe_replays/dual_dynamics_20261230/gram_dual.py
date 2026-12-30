"""Independent metric-from-lengths dual Hodge verifier on affine binary cells."""
import itertools as it,json
from math import factorial,sqrt
import numpy as np
from scipy.linalg import null_space

def types(d,k):
 out=[]
 for code in it.product(range(k+1),repeat=d):
  if set(range(1,k+1))<=set(code):
   p=[(0,)*d]
   for j in range(1,k+1):p.append(tuple(a+int(c==j) for a,c in zip(p[-1],code)))
   out.append(tuple(p))
 return sorted(out)
d=3;n=d+1;T=[types(d,k) for k in range(d+1)]
idx=[{p:i for i,p in enumerate(t)} for t in T]
def boundary(k,q):
 M=np.zeros((len(T[k-1]),len(T[k])),complex)
 for j,p in enumerate(T[k]):
  for l in range(k+1):
   f=p[:l]+p[l+1:];v=f[0];fs=tuple(tuple(a-b for a,b in zip(x,v)) for x in f)
   M[idx[k-1][fs],j]+=(-1)**l*np.exp(1j*np.dot(q,v))
 return M
def measures(g):
 primal=[np.zeros(len(t)) for t in T];dual=[np.zeros(len(t)) for t in T]
 min_bary=1.;min_orth=1.;nflags=0
 for perm in it.permutations(range(d)):
  pts=np.vstack([np.zeros(d),np.cumsum(np.eye(d)[list(perm)],axis=0)])
  z=pts[:,None,:]-pts[None,:,:]
  D=np.einsum('ijk,kl,ijl->ij',z,g,z)
  centers={}
  for k in range(d+1):
   for S in it.combinations(range(n),k+1):
    DS=D[np.ix_(S,S)]; nr=len(S)
    aug=np.block([[DS,np.ones((nr,1))],[np.ones((1,nr)),np.zeros((1,1))]])
    b=np.linalg.solve(aug,np.r_[np.zeros(nr),1])[:-1]
    min_bary=min(min_bary,float(min(b)))
    full=np.zeros(n);full[list(S)]=b;centers[S]=full
    f=pts[list(S)].astype(int);p=tuple(map(tuple,f-f[0]))
    i=idx[k][p]
    if k:
     gram=(DS[0,1:][:,None]+DS[0,1:][None,:]-DS[1:,1:])/2
     pv=sqrt(np.linalg.det(gram))/factorial(k)
    else:pv=1.
    if primal[k][i]:assert abs(primal[k][i]-pv)<1e-11
    primal[k][i]=pv
  for k in range(d+1):
   for S in it.combinations(range(n),k+1):
    f=pts[list(S)].astype(int);p=tuple(map(tuple,f-f[0]));i=idx[k][p]
    rem=set(range(n))-set(S)
    for order in it.permutations(rem):
     cur=S;v=centers[cur];prod=1.
     for j in order:
      nxt=tuple(sorted(cur+(j,)));q=centers[nxt];w=q-v
      # Distances using only the length table and affine coefficients.
      h2=-.5*w@D@w
      assert h2>0
      prod*=sqrt(h2);cur=nxt;v=q
     dual[k][i]+=prod/factorial(d-k);nflags+=1
 return primal,dual,min_bary,nflags
def forms(k):
 inds=list(it.combinations(range(d),k))
 A=np.zeros((len(T[k]),len(inds)))
 for i,p in enumerate(T[k]):
  steps=np.diff(p,axis=0)
  for j,J in enumerate(inds):A[i,j]=(np.linalg.det(steps[:,J])/factorial(k)) if k else 1
 return A,inds
def run(g):
 primal,dual,mb,nflags=measures(g)
 assert mb>0
 M=[q/p for q,p in zip(dual,primal)]
 vol=sqrt(np.linalg.det(g));H=np.linalg.inv(g)
 errs=[];mass=[]
 for k in range(d+1):
  A,inds=forms(k)
  target=vol*np.array([[np.linalg.det(H[np.ix_(I,J)]) if k else 1 for J in inds] for I in inds])
  gram=A.T@(M[k][:,None]*A)
  err=np.max(np.abs(gram-target))
  errs.append(float(err))
  mass.append(float(abs(np.sum(primal[k]*dual[k])-len(inds)*vol)))
  if k:assert np.linalg.norm(boundary(k,np.zeros(d))@(M[k][:,None]*A))<1e-10
 assert max(errs+mass)<1e-10
 # Direct acoustic spectra at finite q, no fitted degree factors.
 cone=[]
 for eps in [.25,.125,.0625,.03125,.015625]:
  v=np.array([1,2,3]);q=eps*v/np.linalg.norm(v);ss=[]
  for k in range(1,d+1):
   B=boundary(k,q)*np.sqrt(M[k])[None,:]/np.sqrt(M[k-1])[:,None]
   s=np.linalg.svd(B,compute_uv=False)**2;s=s[s>1e-14];ss.extend(sorted(s)[:[1,2,1][k-1]])
  target=q@H@q
  cone.append({'q_norm':eps,'relative_cone_error':float(max(abs(np.array(ss)/target-1))),'slopes':(np.array(ss)/target).tolist()})
 return {'min_center_barycentric':mb,'flags':nflags,'harmonic_gram_error':errs,'hybrid_mass_error':mass,'weight_table':[m.tolist() for m in M],'cone':cone}
g0=np.eye(d)-np.ones((d,d))/n
rng=np.random.default_rng(719)
rows=[run(g0)]
for _ in range(5):
 X=rng.normal(size=(d,d));g=g0+.025*(X+X.T)/2
 rows.append(run(g))
# Closed weight law checks independently of the flag enumeration.
for k,p in enumerate(T):
 w=[]
 for f in p:
  bs=[sum(x-y for x,y in zip(a,b)) for a,b in zip(f[1:],f[:-1])]+[n-sum(f[-1])]
  w.append(factorial(k)*sqrt(n)*np.prod([b**max(0,b-2) for b in bs])/n**(d-k))
 assert np.allclose(w,rows[0]['weight_table'][k])
# Exact harmonic flux energy and its metric derivative, no separate stress fit.
# Electric displacement cochain is minimized at fixed cohomological periods;
# magnetic 2-form uses constant integrated periods.
from scipy.linalg import solve
Eflux=np.array([.7,-.4,.9]); Bflux=np.array([.2,.6,-.8])
Bform=np.array([Bflux[2],-Bflux[1],Bflux[0]])
def flux_energy(g):
 p,z,_,_=measures(g);W=[q/r for q,r in zip(z,p)]
 G,_=forms(1);Q,_=forms(2)
 H=G.T@(W[1][:,None]*G)
 ep=W[1]*(G@solve(H,Eflux));bf=Q@Bform
 assert np.linalg.norm(boundary(1,np.zeros(3))@ep)<1e-12
 assert np.linalg.norm(boundary(3,np.zeros(3)).conj().T@bf)<1e-12
 assert np.linalg.norm(G.T@ep-Eflux)<1e-12
 val=.5*np.sum(ep**2/W[1])+.5*np.sum(W[2]*bf**2)
 return val
stress=[]
for _ in range(8):
 X=rng.normal(size=(3,3));g=g0+.015*(X+X.T)/2
 v=sqrt(np.linalg.det(g)); val=flux_energy(g)
 exact=(Eflux@g@Eflux+Bflux@g@Bflux)/(2*v)
 assert abs(exact-val)<1e-12
 grad=(np.outer(Eflux,Eflux)+np.outer(Bflux,Bflux))/(2*v)-val*np.linalg.inv(g)/2
 trace=float(np.trace(grad@g));assert abs(trace+val/2)<1e-12
 h=2e-6;Y=rng.normal(size=(3,3));Y=(Y+Y.T)/2
 deriv=(flux_energy(g+h*Y)-flux_energy(g-h*Y))/(2*h)
 analytic=np.sum(grad*Y)
 assert abs(deriv-analytic)<1e-8
 stress.append({'hamiltonian':val,'energy_error':abs(val-exact),'metric_trace':trace,
  'derivative_residual':abs(deriv-analytic)})
print(json.dumps({'affine_cases':rows,'harmonic_maxwell_stress':stress},indent=2))
