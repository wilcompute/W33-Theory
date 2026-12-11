"""4D Regge 1->5 subdivision control: actual geometric variational gravity.
Flat vertex displacements null exactly by deficit identity, numerical Hessian
rank and off-shell symmetry breaking. Not a full lattice continuum proof.
"""
import numpy as np,itertools as it
from scipy.linalg import null_space
rng=np.random.default_rng(12880)
outer=null_space(np.ones((1,5))) # 5 vertices in R4, regular simplex
assert np.allclose(np.sum(outer,axis=0),0)
tri=list(it.combinations(range(5),2))
cells=[(5,)+tuple(i for i in range(5) if i!=j) for j in range(5)]
bd=np.linalg.norm(outer[:,None,:]-outer[None,:,:],axis=2)
def calc(l):
 dist=np.zeros((6,6));dist[:5,:5]=bd;dist[5,:5]=dist[:5,5]=l
 deficits={t:2*np.pi for t in tri}
 for cell in cells:
  sub=dist[np.ix_(cell,cell)]**2
  G=(sub[0,1:,None]+sub[0,None,1:]-sub[1:,1:])/2
  assert np.linalg.eigvalsh(G)[0]>0
  C=np.vstack([-np.ones(4),np.eye(4)])
  H=C@np.linalg.solve(G,C.T)
  for t in tri:
   if not all(j in cell for j in t):continue
   i,j=[i for i,v in enumerate(cell) if v not in (5,)+t]
   ang=np.arccos(np.clip(-H[i,j]/np.sqrt(H[i,i]*H[j,j]),-1,1));deficits[t]-=ang
 g=np.zeros(5)
 for (i,j),d in deficits.items():
  a,b,c=l[i],l[j],bd[i,j]
  A=np.sqrt((2*a*a*b*b+2*a*a*c*c+2*b*b*c*c-a**4-b**4-c**4)/16)
  g[i]+=d*a*(b*b+c*c-a*a)/(8*A)
  g[j]+=d*b*(a*a+c*c-b*b)/(8*A)
 return np.array(list(deficits.values())),g
def hess(l,h=1e-5):
 H=np.column_stack([(calc(l+h*e)[1]-calc(l-h*e)[1])/(2*h) for e in np.eye(5)])
 assert np.linalg.norm(H-H.T)<1e-6
 return (H+H.T)/2
for bary in [np.ones(5)/5,np.array([.12,.16,.19,.23,.30]),np.array([.1,.2,.15,.35,.2])]:
 x=bary@outer;l=np.linalg.norm(x-outer,axis=1);J=(x-outer)/l[:,None]
 d,g=calc(l);assert np.linalg.norm(d)<1e-10 and np.linalg.norm(g)<1e-10
 H=hess(l);ev=np.linalg.eigvalsh(H)
 assert np.linalg.norm(H@J)<1e-6 and sum(abs(ev)>1e-6)==1
 print('barycenter',bary,'flat Hessian spectrum',ev,'gauge residual',np.linalg.norm(H@J))
 n=null_space(J.T)[:,0]
 # Move along physical curvature direction, then track lifting of four
 # vertex-translation nulls. Off-shell Hessian not a constraint count.
 for eps in [.002,.01]:
  l1=l+eps*n;H1=hess(l1);v=np.linalg.eigvalsh(H1)
  print('off-flat displacement',eps,'deficit norm',np.linalg.norm(calc(l1)[0]),'Hessian eig',v)
  assert min(abs(v))>1e-5
print('PASS genuine 4D Regge variational control; flat symmetry and off-shell lifting, not nonlinear closed constraints')
