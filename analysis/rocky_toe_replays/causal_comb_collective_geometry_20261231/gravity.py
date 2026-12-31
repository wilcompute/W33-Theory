import numpy as np,itertools as it,json
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.linalg import null_space
V=null_space(np.ones((1,5)))/np.sqrt(2)
pairs=list(it.combinations(range(5),2))
def deficit(s):
 out=np.zeros(10,dtype=np.result_type(s))
 for omit in range(5):
  face=[i for i in range(5) if i!=omit]; z=s[face]
  G=(z[:,None]+z[None,:]-1+np.eye(4))/2
  inv=np.linalg.inv(G)
  for k,(i,j) in enumerate(pairs):
   if omit in (i,j):continue
   a,b=[v for v in range(4) if face[v] not in (i,j)]
   out[k]+=np.arccos(-inv[a,b]/np.sqrt(inv[a,a]*inv[b,b]))
 return 2*np.pi-out
def grad(s):
 g=np.zeros(5,dtype=np.result_type(s))
 for (i,j),d in zip(pairs,deficit(s)):
  # area²=(2sisj+2si+2sj-si²-sj²-1)/16
  A=np.sqrt(2*s[i]*s[j]+2*s[i]+2*s[j]-s[i]**2-s[j]**2-1)/4
  g[i]+=d*(s[j]+1-s[i])/(16*A);g[j]+=d*(s[i]+1-s[j])/(16*A)
 return g
rng=np.random.default_rng(281)
rows=[]
nonlin=[]
for i in range(31):
 lam=np.ones(5)/5 if i==0 else rng.dirichlet(np.ones(5)*4)
 x=lam@V;s=np.sum((x-V)**2,axis=1)
 Jac=np.column_stack((2*(x-V),np.ones(5)))
 H=np.array([grad(s+1e-23j*e).imag/1e-23 for e in np.eye(5)]).T
 HH=Jac.T@H@Jac
 assert np.linalg.norm(H-H.T)<1e-8
 assert np.max(abs(HH[:4,:]))<1e-8
 assert HH[-1,-1]>0
 # exact factor candidate
 val=HH[-1,-1];fact=val*np.prod(lam)/(.4-x@x)
 assert abs(fact-1/(2*np.sqrt(5)))<1e-9
 rows.append(dict(lam=lam.tolist(),hcc=val,factor=fact,grad_norm=np.linalg.norm(grad(s)),gauge_residual=np.linalg.norm(HH[:4,:]),jac_det=abs(np.linalg.det(Jac))))
 if i<8:
  # S - S_flat is integrated exact gradient in c, no cancellation of boundary actions.
  F=lambda c:quad(lambda w:sum(grad(s+w)),0,c,epsabs=1e-13)[0]
  c=.002; f=F(c); z=np.sqrt(2*f)
  measure=sum(grad(s+c))/z # dz/dc
  target=.01
  cc=brentq(lambda w:F(w)-target**2/2,1e-8,.01,xtol=1e-14)
  assert abs(F(cc)-target**2/2)<1e-12
  nonlin.append(dict(lam=lam.tolist(),fixed_c=c,action=f,quadratic=val*c*c/2,ratio=f/(val*c*c/2),z_slope=measure,c_for_fixed_z=cc,fixed_z_action=F(cc)))
print(json.dumps(dict(Hessian=rows,nonlinear=nonlin),indent=2))
