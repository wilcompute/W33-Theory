import numpy as np
from scipy.optimize import brentq
a=np.sqrt(3)*np.array([[1.,0.],[-.5,np.sqrt(.75)],[-.5,-np.sqrt(.75)]])
K=np.array([np.roll(np.r_[x,-y,0.,0.],j)[:4] for j in (0,2,4) for x in a for y in a])
D=np.array([1.,-1.,0.,0.])/np.sqrt(2)
def lift(H):
 T=(2*H+np.trace(H)*np.eye(4))/3
 return ((K@T*K).sum(1)-np.trace(T))/27
b=lift(np.outer(D,D))
def trial(u,w,r):
 c,s=np.cos(r),np.sin(r)
 R=np.array([[c,-s],[s,c]])
 def L(x,y):
  H=np.zeros((4,4))
  H[2:,2:]=R@np.diag([x,y])@R.T
  return lift(H)
 p=1/27+L(-np.sin(u)**2,np.sinh(u)**2)
 v=L(-np.sin(2*u),np.sinh(2*u))
 z=L(-2*np.cos(2*u),2*np.cosh(2*u))
 return w*w*(v*v/(4*p*p)-z/(2*p))
import itertools,json
pairs=list(itertools.combinations_with_replacement(range(4),2))
W=np.column_stack([K[:,i]*K[:,j] for i,j in pairs])
basis=np.column_stack((np.ones(27),W))
U=np.linalg.svd(basis)[0][:,11:]
out=[]
for r in [0,.21,np.pi/4]:
 def det(u,w):
  return 1+b@trial(u,w,r)
 root=brentq(lambda u:det(u,2),0,.5)
 q=trial(root,2,r)
 corr=U.T@q
 constrained=np.column_stack((basis,K))
 locked=float(np.linalg.norm(np.linalg.svd(constrained)[0][:,15:].T@q))
 assert locked<1e-10
 M=W+np.outer(q,[D[i]*D[j] for i,j in pairs])
 J=np.column_stack((np.ones(27),M))
 assert abs(det(root,2))<1e-10 and np.linalg.matrix_rank(J,tol=1e-7)==11
 out.append(dict(angle=r,det_at_half=det(.5,1),root_phase=root,
                 residual=det(root,2),locked_spare=locked,spare_response=float(np.linalg.norm(corr)),
                 augmented_min_singular=float(np.linalg.svd(J,compute_uv=False)[-1])))
print(json.dumps(out,indent=2))
