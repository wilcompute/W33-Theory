"""Face Gram matching, rotation-selecting exchange cost and nonlinear normal twist."""
from pathlib import Path
import json,itertools as it
import numpy as np
from scipy.spatial.transform import Rotation
def sqrtm(a):
 v,u=np.linalg.eigh(a);assert min(v)>0;return (u*np.sqrt(v))@u.T
def optimal(A,B):
 # Minimize ||B-R A||² over proper rotations using rank-two Procrustes.
 U,s,V=np.linalg.svd(B@A.T);C=np.eye(3);C[-1,-1]=np.linalg.det(U@V)
 return U@C@V
def minimal(a,b):
 v=np.cross(a,b);c=a@b;K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]])
 return np.eye(3)+K+K@K/(1+c)
def angle(R,n):return np.dot(Rotation.from_matrix(R).as_rotvec(),n)
def run():
 rng=np.random.default_rng(844)
 maxb=0;maxshape=0
 for _ in range(80):
  A=rng.normal(size=(3,2));B=rng.normal(size=(3,2))
  R=optimal(A,B);f=np.linalg.norm(B-R@A)**2
  ga=A.T@A;gb=B.T@B;root=sqrtm(sqrtm(ga)@gb@sqrtm(ga))
  bu=np.trace(ga)+np.trace(gb)-2*np.trace(root)
  maxb=max(maxb,float(abs(f-bu))); assert abs(f-bu)<1e-10
  # exact compatible shape using independent local rotations
  U=Rotation.random(random_state=rng).as_matrix();B=U@A;R=optimal(A,B)
  maxshape=max(maxshape,float(np.linalg.norm(R-U)));assert np.linalg.norm(R-U)<1e-10
 def face(c):
  F=sqrtm(np.block([[np.eye(2),c[:,None]],[c[None,:],np.ones((1,1))]]));V=F[:,:2];n=np.cross(V[:,0],V[:,1]);O=np.column_stack([V,n])
  assert np.linalg.norm(O.T@O-np.eye(3))<1e-12
  # symmetric tangential 2×2 block ⇒ O is exactly shortest rotation from normal e3.
  assert np.linalg.norm(O-minimal(np.array([0,0,1]),n))<1e-12
  return V,n,O
 rows=[]
 for a,b in [(np.array([1.,0]),np.array([0,1.])),(np.array([.4,.7]),np.array([-.3,.6]))]:
  for lam in [.4,.2,.1,.05,.025,.0125]:
   A,na,U=face(lam*a);B,nb,V=face(lam*b)
   R=V@U.T;R0=minimal(na,nb);tau=angle(R@R0.T,nb)
   solid=2*np.arctan2(np.cross(na,nb)[2],1+na[2]+nb[2]+na@nb)
   # orientation sign chosen by R→R0 comparison
   assert abs(tau+solid)<1e-12
   err=np.linalg.norm(B-R0@A)**2;assert abs(err-4*(1-np.cos(tau)))<1e-12
   rows.append(dict(a=a.tolist(),b=b.tolist(),lambda_=lam,twist=float(tau),solid_angle=float(solid),scaled_abs_twist=float(abs(tau)/lam**2),expected_abs_limit=float(abs(np.linalg.det(np.array([a,b])))/8),normal_only_cost=float(err)))
 return dict(procrustes_cases=80,maximum_Bures_residual=maxb,maximum_shape_rotation_residual=maxshape,twist_cases=rows)
if __name__=='__main__':
 out=run();Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
