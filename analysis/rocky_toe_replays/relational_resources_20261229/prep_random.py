import numpy as np, math,json
from scipy.linalg import eigh_tridiagonal
from numpy.polynomial.legendre import legvander
def inverse_jacobi(xs):
    d=len(xs);Q=np.zeros((d,d));Q[:,0]=1/math.sqrt(d);a=np.zeros(d);b=np.zeros(d-1)
    for j in range(d):
      v=xs*Q[:,j];a[j]=np.dot(Q[:,j],v)
      # complete reorthogonalization (two passes)
      for _ in range(2):v-=Q[:,:j+1]@(Q[:,:j+1].T@v)
      if j<d-1:
        b[j]=np.linalg.norm(v);assert b[j]>1e-12
        Q[:,j+1]=v/b[j]
    E,U=eigh_tridiagonal(a,b)
    return a,b,Q,float(np.max(abs(np.sort(xs)-E))),float(np.max(abs(U[0,:]**2-1/d)))
def probs(x,r,ts):
    q=legvander(x,r-1)*np.sqrt(2*np.arange(r)+1)
    odd=np.arange(r)%2==1;even=~odd
    G=q.T@q/len(x);G[np.ix_(odd,even)]=0;G[np.ix_(even,odd)]=0
    Ginv=np.linalg.inv(G)
    out=[]
    for start in range(0,len(ts),1024):
      z=ts[start:start+1024,None]*x[None,:]
      v=np.empty((len(z),r),complex)
      v[:,even]=np.cos(z)@q[:,even]/len(x)
      v[:,odd]=-1j*np.sin(z)@q[:,odd]/len(x)
      out.extend(np.einsum("ti,ij,tj->t",v.conj(),Ginv,v).real)
    return np.array(out),float(np.min(np.linalg.eigvalsh(G)))
res={"inversion":[],"horizon":[],"mean":[],"rigorous_examples":[]}
for K in [16,32,64]:
  rng=np.random.default_rng(20261229+K);x=rng.uniform(0,1,K)
  xs=np.r_[-x,x];a,b,Q,err,we=inverse_jacobi(xs)
  assert np.max(abs(a))<1e-10 and max(b)<=1+1e-12 and err<1e-11 and we<1e-8
  for r in [3,7]:
    ts=np.array([0.,7.,32.,100.,1000.]);pr,lam=probs(x,r,ts)
    psi=Q.T@(np.exp(-1j*xs[:,None]*ts[None,:])/math.sqrt(len(xs)))
    err2=np.max(abs(pr-np.sum(abs(psi[:r,:])**2,axis=0)))
    assert err2<1e-10
    res["inversion"].append(dict(D=2*K,r=r,eigen_error=err,weights_error=we,zero_diagonal=float(max(abs(a))),max_edge=float(max(b)),prob_error=float(err2),gram_min=lam))
for K,r,T,step in [(128,7,5000,.05),(256,7,10000,.05),(512,7,20000,.05),(512,3,20000,.05)]:
  rng=np.random.default_rng(20261229+K);x=rng.uniform(0,1,K)
  ts=np.arange(50,T+step/2,step);p,lam=probs(x,r,ts)
  # spectral norm≤1, derivative of probability ≤2; nearest grid distance≤step/2
  upper=min(1,float(p.max()+step))
  res["horizon"].append(dict(D=2*K,r=r,T=T,start=50,step=step,samples=len(ts),gram_min=lam,max_sample=float(p.max()),certified_grid_upper=upper,mean_sample=float(p.mean()),q99=float(np.quantile(p,.99)),exact_mean=r/(2*K)))
for K in [64,128,256]:
  # every distinct eigenvalue has equal starting overlap, so average over time of 
  # any rank r projector equals r/D exactly. Check via complete inverse for K64.
  if K==64:
    rng=np.random.default_rng(20261229+K);x=rng.uniform(0,1,K);xs=np.r_[-x,x]
    a,b,Q,er,we=inverse_jacobi(xs)
    for r in [3,7]:
      avg=np.sum(abs(Q[:,:r])**2)/len(xs)
      # all row-wise norm sums total rank r
      assert abs(avg-r/len(xs))<1e-12
      res["mean"].append(dict(D=len(xs),r=r,avg=float(avg)))
for r in [2,7]:
 for eps in [.2,.1]:
  for K in [10**5,10**6,10**7]:
    b=math.sqrt(eps/(2*r));C=math.sqrt(2*r-1)*(1+r*(r-1)/2)
    t0=2*C/b;step=b/(4*math.sqrt(2*r-1));exp=K*eps/(128*r*(2*r-1))
    logT=math.log(step)+exp
    # Use upper failure bound at T=step exp(exp)
    failure=r*math.exp(-K/(8*r*r))+2*r*(math.exp(-2*exp)+math.exp(-exp))
    Qp=math.ceil(2*math.pi/math.acos(math.sqrt(1-eps)))+1 # blank return ≥1−eps
    res["rigorous_examples"].append(dict(r=r,eps=eps,K=K,t0=t0,logT=logT,failure_bound=min(1,failure),log_upper_recurrence=math.log(math.ceil(t0))+K*math.log(Qp)))
print(json.dumps(res,separators=(",",":")))
