"""Two coupled FCC tetrahedra with delta/f intertwiners (valence<=3),
plus exact Gauss-invariant dynamical adjoint string screening on an FCC path.
Explicit projected finite models, not full continuum Yang-Mills."""
import numpy as np,itertools as it
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from toe_20261211_e8_fcc_theta_recoupling import vertex
P=np.array([(0,0,0),(0,1,1),(1,0,1),(1,1,0),(-1,0,1),(-1,1,0)])
edges=[(a,b) for a,b in it.combinations(range(6),2) if sum((P[a]-P[b])**2)==2]
assert len(edges)==11
faces=[tuple(edges.index(e) for e in it.combinations(t,2)) for t in it.combinations(range(6),3) if all(e in edges for e in it.combinations(t,2))]
assert len(faces)==8
at=[[i for i,e in enumerate(edges) if v in e] for v in range(6)]
states=[s for s in it.product([0,1],repeat=len(edges)) if all(sum(s[i] for i in a) in [0,2,3] for a in at)]
ix={s:i for i,s in enumerate(states)};E=np.array([sum(s) for s in states])
triv=np.array([any(sum(s[i] for i in a)==3 for a in at) for s in states])
print('FCC edges,faces,physical projected states,theta-containing',len(edges),len(faces),len(states),sum(triv))
def parity(xs):return (-1)**sum(a>b for a,b in it.combinations(xs,2))
def local(old,new,s,D):
 if s<=1:return vertex(old,new,s,D)
 if s==2 and old in [(1,0),(0,1)] and new==old[::-1]:return 1.
 return 0.
def plaquette(face,d,lam):
 rows=[];cols=[];data=[]
 for i,s in enumerate(states):
  for v in it.product([0,1],repeat=3):
   z=list(s)
   for k,x in zip(face,v):z[k]=x
   j=ix.get(tuple(z))
   if j is None:continue
   amp=lam**sum(s[k]*z[k] for k in face)/d**1.5
   for a in at:
    act=[k for k in face if k in a]
    if not act:continue
    sp=[k for k in a if k not in face and s[k]]
    old=tuple(s[k] for k in act);new=tuple(z[k] for k in act)
    amp*=local(old,new,len(sp),d)
    if sum(old)+len(sp)==3:amp*=parity([k for k in act if s[k]]+sp)
    if sum(new)+len(sp)==3:amp*=parity([k for k in act if z[k]]+sp)
   if amp:rows.append(j);cols.append(i);data.append(amp)
 W=coo_matrix((data,(rows,cols)),shape=(len(states),)*2).tocsr()
 assert np.linalg.norm((W-W.T).data)<1e-12
 return W
for d in [3,248]:
 for lam in [0,1]:
  W=sum(plaquette(f,d,lam) for f in faces)
  assert (W[triv,:][:,~triv].nnz==0)==(lam==0)
  for g in [.5,1,3]:
   h=diags(E)-g*W;e,V=eigsh(h,k=3,which='SA',v0=np.ones(len(E)))
   o=np.argsort(e);e=e[o];p=abs(V[:,o[0]])**2
   print('FCC d,lambda,g',d,lam,g,'ground',e[0],'gap',e[1]-e[0],'trivalent prob',p@triv,'link count',p@E,flush=True)
# String on FCC nearest-neighbor straight path: at each vertex include
# dynamic matter 1+adj and optional static endpoint adj. Invariant
# even sector, total incidence 0 or2, unique normalized delta.
# On each edge toggle link AND matter at both endpoints. At one vertex,
# spectator=0 (vacuum->adj pair): sqrt(d); spectator=1 (swap):1.
# Divide by d so vacuum pair creation has amplitude1.
def string(L,d,g,m,static):
 N=1<<L;rows=[];cols=[];data=[];e=[];counts=[];charges=[]
 for i in range(N):
  bits=[(i>>j)&1 for j in range(L)]
  b=[static]+bits+[static]
  q=[b[j]^b[j+1] for j in range(L+1)]
  e.append(sum(bits)+m*sum(q));counts.append(sum(bits));charges.append(sum(q))
  for j in range(L):
   amp=d**(-.5*(b[j]+b[j+2]))
   rows.append(i);cols.append(i^(1<<j));data.append(-g*amp)
 H=diags(e)+coo_matrix((data,(rows,cols)),shape=(N,N)).tocsr()
 assert np.linalg.norm((H-H.T).data)<1e-12
 vals,V=eigsh(H,k=2,which='SA',tol=1e-11,v0=np.ones(N));o=np.argsort(vals);p=abs(V[:,o[0]])**2
 return vals[o[0]],vals[o[1]]-vals[o[0]],p@counts,p@charges
# Exact g=0 string breaking energy min(L,2m), verified occupancy enumeration.
m=2.25
for L in range(2,13):
 for static in [0,1]:
  vals=[]
  for i in range(1<<L):
   b=[static]+[(i>>j)&1 for j in range(L)]+[static]
   vals.append(sum(b[1:-1])+m*sum(x^y for x,y in zip(b,b[1:])))
  assert min(vals)==(min(L,2*m) if static else 0)
for d in [3,248]:
 for L in range(2,13):
  a=string(L,d,.35,m,0);b=string(L,d,.35,m,1)
  print('string d,L',d,L,'static potential',b[0]-a[0],'gap',b[1],'excess links',b[2]-a[2],'excess matter',b[3]-a[3],flush=True)
# All finite string dynamics within exact even singlet sector, not a
# pure Yang-Mills screening proof (dynamical adjoint matter supplied).
print('PASS coupled FCC projected spin networks and dynamical adjoint screening control')
