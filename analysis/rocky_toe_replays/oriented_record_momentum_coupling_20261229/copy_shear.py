"""Two-copy invariant measured by copy-index shears, and finite estimator variance."""
import numpy as np,json
from numpy.polynomial.hermite import hermgauss
import itertools
rng=np.random.default_rng(111)
rows=[]
for d in (2,3,4):
 z,w=hermgauss(4);pts=np.array(list(itertools.product(z,repeat=d)));ww=np.array([np.prod(t) for t in itertools.product(w,repeat=d)])/np.pi**(d/2)
 for t in range(4):
  a=rng.normal(size=(d,d));A=np.eye(d)+a@a.T
  z0=rng.normal(size=(d,d));P=(z0+z0.T)/4;B=4*A@P@A
  x=np.linalg.solve(np.linalg.cholesky(A).T,pts.T).T
  # product quadrature for Q+R and rotation Q-R acting on identical pointers.
  ab=x@A@x.T;bb=x@B@x.T
  qs=float(4*np.sum((ab**2+bb**2)*ww[:,None]*ww[None,:]))
  expected=d+np.trace(np.linalg.solve(A,B)@np.linalg.solve(A,B))
  traceD=-np.trace(np.linalg.solve(A,B))/2
  K=(qs/4-d/4-traceD**2/(d-1))/4
  target=np.trace(P@A@P@A)-np.trace(P@A)**2/(d-1)
  assert abs(qs-expected)<1e-9 and abs(K-target)<1e-9
  rows.append(dict(d=d,copyShearVariance=qs,expected=float(expected),pairedK=float(K),target=float(target)))
# vacuum variance: independent centered unit-normalized symmetric generator outcomes each variance 1/2.
# Two-copy K=sum c_i X_i Y_i/4; isotropic generator covariance I/2.
# U-statistic of each generator uses M independent single-record results.
d=3;m=d*(d+1)//2;coeff=np.array([1.]*(m-1)+[-1/(d-1)])
exact=float(np.sum(coeff**2)/64)
ust=[]
for M in (8,16,32,64,128):
 # independent record groups; simple centered iid normal surrogate validates estimator combinatorics
 # NOT a simulation of the dilation outcome spectral law. Formula needs only first 2 moments.
 a=rng.normal(scale=1/np.sqrt(2),size=(6000,m,M))
 u=(a.sum(axis=2)**2-(a*a).sum(axis=2))/(M*(M-1))
 vals=u@coeff/4
 predicted=2*exact/(M*(M-1))
 ust.append(dict(M=M,totalRecords=m*M,surrogateVariance=float(vals.var()),analyticVariance=float(predicted)))
print(json.dumps(dict(rows=rows,rawTwoCopyVariance=exact,estimatorChecks=ust),indent=2))
