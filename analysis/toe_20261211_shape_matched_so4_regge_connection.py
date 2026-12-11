"""Shape-matched SO(4) connection on curved 1-to-5 Regge complex.
Connection eliminated by gluing; independent Palatini dynamics not claimed."""
import numpy as np,itertools as it
from scipy.linalg import null_space
from toe_20261211_regge_15_vertex_symmetry_control import outer,bd,calc,hess,cells
def geometry(l):
 dist=np.zeros((6,6));dist[:5,:5]=bd;dist[5,:5]=dist[:5,5]=l
 X=[];flat=np.vstack([outer,np.zeros(4)])
 for cell in cells:
  ds=dist[np.ix_(cell,cell)]**2;G=(ds[0,1:,None]+ds[0,None,1:]-ds[1:,1:])/2
  a=np.linalg.cholesky(G)
  # Orient each local coordinate frame consistently with flat reference.
  if np.linalg.det(a)*np.linalg.det(flat[list(cell[1:])]-flat[cell[0]])<0:a[:,-1]*=-1
  X.append(dict(zip(cell,np.vstack([np.zeros(4),a]))))
 def frame(c,shared):
  z=X[c];V=np.stack([z[i]-z[shared[0]] for i in shared[1:]],axis=1)
  q,r=np.linalg.qr(V,mode='complete');q[:,:3]*=np.sign(np.diag(r[:3,:3]))
  q[:,3]*=np.linalg.det(q)
  return q,V
 O={}
 for i,j in it.combinations(range(5),2):
  shared=sorted(set(cells[i])&set(cells[j]));q,v=frame(i,shared);p,w=frame(j,shared)
  M=p@q.T;assert np.allclose(M@v,w) and np.isclose(np.linalg.det(M),1)
  O[i,j]=M;O[j,i]=M.T
 return X,O
def check(l):
 X,O=geometry(l);deficits,_=calc(l);errors=[]
 for d,t in zip(deficits,it.combinations(range(5),2)):
  h=(5,)+t;cy=[i for i,c in enumerate(cells) if set(h)<=set(c)]
  i,j,k=cy;M=O[k,i]@O[j,k]@O[i,j]
  V=np.stack([X[i][a]-X[i][5] for a in t],axis=1)
  assert np.allclose(M@V,V)
  # Oriented normal rotation magnitude; tr gives cos deficit independent of orientation.
  errors.append(abs((np.trace(M)-2)/2-np.cos(d)))
 assert max(errors)<1e-10
 return max(errors),np.linalg.norm(deficits)
l=np.linalg.norm(outer,axis=1)
for eps in [0,.002,.01,.04]:
 ll=l+eps*np.ones(5)/np.sqrt(5);err,d=check(ll);H=hess(ll)
 print('length displacement',eps,'holonomy/deficit cosine residual',err,'curvature norm',d,'Hessian eigenvalues',np.linalg.eigvalsh(H))
# Gauge rotations of local frames act by conjugation on closed holonomy.
rng=np.random.default_rng(12883);X,O=geometry(l+.01)
G=[]
for _ in X:
 q,_=np.linalg.qr(rng.normal(size=(4,4)));q[:,0]*=np.linalg.det(q);G.append(q)
M=O[2,0]@O[1,2]@O[0,1]
M1=(G[0]@O[2,0]@G[2].T)@(G[2]@O[1,2]@G[1].T)@(G[1]@O[0,1]@G[0].T)
assert np.allclose(M1,G[0]@M@G[0].T)
# Shared length constraints in duplicated cotangent coordinates: 
# C=lL-lR, G=pL-pR; Poisson bracket {C,G}=2I.
n=6;I=np.eye(2*n);J=np.block([[np.zeros_like(I),I],[-I,np.zeros_like(I)]])
C=np.hstack([np.eye(n),-np.eye(n),np.zeros((n,2*n))]);D=np.hstack([np.zeros((n,2*n)),np.eye(n),-np.eye(n)])
assert np.array_equal(C@J@C.T,np.zeros((n,n))) and np.array_equal(C@J@D.T,2*np.eye(n))
print('shape equality and momentum-difference gauge fixing form canonical second-class rank12; not gravitational Hamiltonian algebra')
print('PASS shape-matched SO4 holonomies reproduce Regge deficits; connection kinematically determined')
