"""One exact local nonlinear optical reduction on the Freudenthal cube."""
import itertools as it,json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from fractions import Fraction as F
R=[(1,0,0),(1,1,0),(0,1,0),(0,1,1),(0,0,1),(1,0,1)]
A=(0,0,0); B=(1,1,1)
sort=lambda x,y:tuple(sorted((x,y)))
body=sort(A,B)
edges=sorted(set([sort(A,r)for r in R]+[sort(B,r)for r in R]+[sort(R[i],R[(i+1)%6])for i in range(6)]))
def edgeq(g,a,b):
 d=np.array(b)-a;return float(d@g@d)
def deficit(q,Q):
 l=np.sqrt(Q)
 z=np.array([(q[sort(A,r)]-q[sort(B,r)]+Q)/(2*l)for r in R])
 rr=np.array([q[sort(A,r)]for r in R])-z*z
 if np.min(rr)<=0: raise ValueError('nonpositive radii')
 fac=np.array([(rr[i]+rr[(i+1)%6]+(z[i]-z[(i+1)%6])**2-q[sort(R[i],R[(i+1)%6])])/(2*np.sqrt(rr[i]*rr[(i+1)%6]))for i in range(6)])
 if np.max(abs(fac))>=1:raise ValueError('degenerate tetrahedron')
 return 2*np.pi-sum(np.arccos(fac))
def reduced(q,Q0):
 return brentq(lambda Q:deficit(q,Q),Q0*.94,Q0*1.06,xtol=5e-15)
def local(g,rng):
 q={e:edgeq(g,*e)for e in edges};Q0=edgeq(g,*body)
 assert abs(deficit(q,Q0))<1e-12
 h=1e-6;grad=[];errors=[];flat=0
 for e in edges:
  qp=dict(q);qm=dict(q);qp[e]+=h;qm[e]-=h
  actual=(reduced(qp,Q0)-reduced(qm,Q0))/(2*h)
  wanted=-.5 if A not in e and B not in e else .5 if sum(abs(np.array(e[0])-e[1]))==2 else 0
  errors.append(abs(actual-wanted));grad.append(actual)
 # Recover body from actual random 8-vertex embedding.
 C=np.linalg.cholesky(g).T;points=[A,B]+R
 max_linear=0
 for k in range(100):
  X={r:C@np.array(r)+rng.normal(size=3)*.002 for r in points}
  qp={e:float(np.dot(X[e[0]]-X[e[1]],X[e[0]]-X[e[1]]))for e in edges}
  want=float(np.dot(X[A]-X[B],X[A]-X[B]))
  actual=reduced(qp,Q0);flat=max(flat,abs(actual-want))
  approx=Q0+sum(gd*(qp[e]-q[e])for gd,e in zip(grad,edges))
  max_linear=max(max_linear,abs(approx-want))
 assert max(errors)<1e-7 and flat<1e-11
 Hess=(deficit(q,Q0+h)-deficit(q,Q0-h))/(2*h)/(2*np.sqrt(Q0))
 # exact earlier normalized body Hessian
 assert abs(Hess+1/(2*np.sqrt(np.linalg.det(g))))<1e-7
 return dict(edge_derivatives=grad,max_linear_residual=max(errors),max_embedding_recovery=flat,max_linear_only_embedding_error=max_linear,body_action_hessian=Hess,expected_body_hessian=-1/(2*np.sqrt(np.linalg.det(g))))
def global_test(g,n):
 coords=list(it.product(range(n),repeat=3));D=[d for d in it.product((0,1),repeat=3)if any(d)];Q0=edgeq(g,*body)
 def key(x,d):return tuple(np.array(x)%n),tuple(d)
 Q={key(x,d):edgeq(g,A,d)for x in coords for d in D}
 stars=[]
 for x in coords:
  x=np.array(x)
  def k(a,b):return key(x+a,np.array(b)-a)
  stars.append(([k(*e)for e in edges],k(*body)))
 Q[key(A,(1,1,0))]+=.007
 roots=[]
 for es,b in stars:
  qp={e:Q[k] for e,k in zip(edges,es)}
  Q[b]=reduced(qp,Q0);roots.append(abs(deficit(qp,Q[b])))
 # full Regge deficits from all tetra; direct angle via orthogonal projection to edge
 de={k:2*np.pi for k in Q}
 for x in coords:
  x=np.array(x)
  for perm in it.permutations(range(3)):
   vv=np.vstack([np.zeros(3,int),np.cumsum(np.eye(3,dtype=int)[list(perm)],axis=0)])
   q=np.zeros((4,4))
   for i,j in it.combinations(range(4),2):
    q[i,j]=q[j,i]=Q[key(x+vv[i],vv[j]-vv[i])]
   for i,j in it.combinations(range(4),2):
    k,l=sorted(set(range(4))-{i,j});a=np.sqrt(q[i,j])
    z1=(q[i,k]+q[i,j]-q[j,k])/(2*a);z2=(q[i,l]+q[i,j]-q[j,l])/(2*a)
    r1=q[i,k]-z1*z1;r2=q[i,l]-z2*z2
    c=(r1+r2+(z1-z2)**2-q[k,l])/(2*np.sqrt(r1*r2))
    de[key(x+vv[i],vv[j]-vv[i])]-=np.arccos(c)
 bb=[abs(de[k])for k in Q if k[1]==B];others=[abs(de[k])for k in Q if k[1]!=B]
 action=sum(np.sqrt(Q[k])*de[k] for k in Q)
 assert max(bb)<1e-10 and max(others)>1e-4
 return dict(cubes=len(stars),max_body_deficit=max(bb),max_nonbody_deficit=max(others),nonbody_curved_edges=int(sum(x>1e-9 for x in others)),action=action,max_body_solve_residual=max(roots))
if __name__=='__main__':
 rng=np.random.default_rng(92);metrics=[np.eye(3),np.eye(3)-np.ones((3,3))/4,np.array([[2,.2,.1],[.2,1,.3],[.1,.3,1.4]])]
 out=dict(local=[local(g,rng)for g in metrics],global_tests=[global_test(g,3)for g in metrics])
 print(out);Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
