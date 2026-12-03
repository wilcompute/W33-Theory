import numpy as np,json
from scipy.linalg import expm,eigh,expm_frechet
X=np.roll(np.eye(3),1,axis=0);A=X+X.T;B=np.diag([2.,-1.,-1.])
def rho(t,g):
 K=t*A+g*B;ev,U=eigh(K);Z=np.exp(ev).sum();r=(U*np.exp(ev)/Z)@U.T
 return K,np.log(Z),r
def ent(r): 
 e=np.linalg.eigvalsh(r);return float(-np.sum(e*np.log(e)))
def calc(t,g):
 K,L,r=rho(t,g);Z=np.exp(L);rD=expm_frechet(K,B,compute_expm=False)/Z-r*np.trace(r@B)
 chi=float(np.trace(rD@B));p=np.diag(r);dp=np.diag(rD);fisher=float(np.sum(dp*dp/p));rows=[]
 for eps in [.1,.03,.01,.003,.001]:
  K1,L1,r1=rho(t,g+eps);q=np.diag(r1);D=float(eps*np.trace(r1@B)-L1+L);Dcl=float(np.sum(q*np.log(q/p)))
  assert D+1e-13>=Dcl>=-1e-13
  rows.append(dict(eps=eps,full_D=D,Z_only_D=Dcl,none_D=0.,full_hessian=2*D/eps**2,Z_only_hessian=2*Dcl/eps**2,entropy_change=ent(r1)-ent(r),modular_change=float(-np.trace((r1-r)@K)),curvature_change=float(np.trace((r1-r)@B))))
 assert chi+1e-12>=fisher>=0
 return dict(t=t,g=g,full_BKM=chi,Z_only_Fisher=fisher,none=0.,curvature_susceptibility=chi,rows=rows)
out=[calc(t,g) for t,g in [(0,.2),(.5,.2),(1,.2),(1.5,-.4)]]
print('RESULT '+json.dumps(dict(cases=out,scope='Exact logical subsystem channel reductions derived from finite-field orbit ranks; numerical 3x3 Gibbs comparator with supplied curvature phase B=Z+Zdagger. Smooth relative entropy first law, not metric-area response or Einstein equation.')),flush=True)
