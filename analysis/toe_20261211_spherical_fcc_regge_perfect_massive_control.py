"""Constant-curvature spherical FCC simplex 5-to-1 perfect Regge
control, analytic Schlaefli Hessian, and exact massive 1D scalar
Hamilton principal action (Euclidean and Lorentzian). Not full 4D HDA."""
import numpy as np,itertools as it
from scipy.linalg import null_space
from numpy.polynomial.legendre import leggauss
from collections import defaultdict
from math import factorial
P=np.array([[0,0,0,0],[0,1,1,0],[1,0,1,0],[1,1,0,0],[0,0,0,1]],float)
# Unit sphere, curvature+1; central projection of scaled FCC simplex.
P=np.c_[.45*P,np.ones(5)];P/=np.linalg.norm(P,axis=1)[:,None]
coarse=[tuple(range(5))];fine=[tuple(i for i in range(6) if i!=j) for j in range(5)]
def angles(G):
 H=np.linalg.inv(G);D=np.sqrt(np.diag(H))
 C=-H/np.outer(D,D);return np.arccos(np.clip(C,-1,1))
def angle_diff(G,dG):
 H=np.linalg.inv(G);J=-H@dG@H;D=np.sqrt(np.diag(H));C=-H/np.outer(D,D)
 dC=-J/np.outer(D,D)-C*(np.diag(J)[:,None]/np.diag(H)[:,None]+np.diag(J)[None,:]/np.diag(H)[None,:])/2
 i,j=np.triu_indices(len(G),1);A=np.zeros_like(G);A[i,j]=A[j,i]=-dC[i,j]/np.sqrt(1-C[i,j]**2)
 return A
def evaluate(G,S):
 A={};D=defaultdict(float)
 for s in S:
  a=angles(G[np.ix_(s,s)])
  for i,j in it.combinations(range(5),2):
   t=tuple(v for k,v in enumerate(s) if k not in [i,j]);D[t]+=a[i,j]
 for t in D:
  a=angles(G[np.ix_(t,t)])
  A[t]=np.sum(a[np.triu_indices(3,1)])-np.pi
 keys=sorted(D);return np.array([A[t] for t in keys]),np.array([(2*np.pi if 5 in t else np.pi)-D[t] for t in keys]),keys
# Duffy quadrature on barycentric simplex. Radial projection Jacobian
# |det(P)| / ||sum_i lambda_i P_i||^5.
def volume(Q,n):
 x,w=leggauss(n);x=(x+1)/2;w=w/2
 y=np.array(list(it.product(x,repeat=4)));wt=np.prod(np.array(list(it.product(w,repeat=4))),axis=1)
 v=np.ones(len(y));b=[]
 for j in range(4):
  b.append(v*y[:,j]);wt*=v;v*=1-y[:,j]
 b.append(v)
 X=np.array(b).T@Q
 return abs(np.linalg.det(Q))*np.sum(wt/np.linalg.norm(X,axis=1)**5)
A,D,_=evaluate(P@P.T,coarse);V=volume(P,12);S0=A@D+3*V
assert abs(V-volume(P,8))<1e-10
rng=np.random.default_rng(1211)
for w in [np.ones(5)/5,*rng.dirichlet(np.ones(5)*3,4)]:
 x=w@P;x/=np.linalg.norm(x);Q=np.vstack([P,x]);G=Q@Q.T
 A,D,keys=evaluate(G,fine);vf=sum(volume(Q[list(s)],12) for s in fine)
 assert abs(vf-V)<1e-10
 assert abs(A@D+3*vf-S0)<1e-10
 internal=np.array([5 in t for t in keys]);assert np.max(abs(D[internal]))<1e-10
 JA=np.zeros((5,len(keys)));JD=JA.copy()
 for k in range(5):
  dG=np.zeros((6,6));dG[k,5]=dG[5,k]=1
  for j,t in enumerate(keys):
   a=angle_diff(G[np.ix_(t,t)],dG[np.ix_(t,t)]);JA[k,j]=a[np.triu_indices(3,1)].sum()
  for s in fine:
   a=angle_diff(G[np.ix_(s,s)],dG[np.ix_(s,s)])
   for i,j in it.combinations(range(5),2):
    t=tuple(v for k,v in enumerate(s) if k not in [i,j]);JD[k,keys.index(t)]-=a[i,j]
 H=JA@JD.T;ev=np.linalg.eigvalsh((H+H.T)/2)
 assert np.linalg.norm(H-H.T)<1e-7
 assert np.linalg.norm(H@P@null_space(x[None,:]))<1e-7
 assert np.sum(abs(ev)>1e-6)==1
 print('spherical placement',w.tolist(),'volume',vf,'action',A@D+3*vf,'Hessian spectrum',ev.tolist())
 # Off-shell perturbation of the five geodesic cosines normal to
 # embedding locus: generic nonzero deficits, not an exact symmetry.
 n=null_space((P@null_space(x[None,:])).T)[:,0]
 G1=G.copy();G1[:5,5]+=1e-4*n;G1[5,:5]+=1e-4*n
 _,D1,_=evaluate(G1,fine);assert np.max(abs(D1[internal]))>1e-5
 print('off-shell deficit norm',np.linalg.norm(D1[internal]))
# 1D massive perfect action: on interval T, boundary Hessian
# omega [[coth,-csch],[-csch,coth]] (Euclidean) or omega [[cot,-csc],...]
# (Lorentzian). Composition by exact stationarity, including negative
# eigenvalues and caustics in real time, not positive Euclidean measure.
def principal(t,m,lor):
 f,g=(np.cos,np.sin) if lor else (np.cosh,np.sinh)
 return m/g(m*t)*np.array([[f(m*t),-1],[-1,f(m*t)]])
def coarsegr(t,s,m,lor):
 A=np.zeros((3,3));A[:2,:2]+=principal(t,m,lor);A[1:,1:]+=principal(s,m,lor)
 b=[0,2];return A[np.ix_(b,b)]-np.outer(A[b,1],A[1,b])/A[1,1]
for lor in [False,True]:
 for t,s,m in [(.1,.7,1),(.3,.5,2),(.7,.8,1.2)]:
  K=principal(t+s,m,lor);assert np.allclose(K,coarsegr(t,s,m,lor),atol=1e-12)
print('PASS curved spherical Regge subdivision and exact massive 1D perfect actions; no arbitrary curved 4D or Lorentzian gravity closure')
