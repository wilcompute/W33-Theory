"""Projected Haar E8 adjoint Wilson links with variable occupations,
all five 4-valent channels, and dynamical adjoint matter on a square.
Truncation 1+adj only; local electric/matter costs supplied, no continuum."""
import itertools as it,numpy as np
from functools import lru_cache
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from toe_20261211_e8_four_valent_crossing_dynamics import P,T,U,dims,reps
d=248;ca=60
D=np.diag(np.sqrt(dims));P=np.array(P,float)
def cross(S):return D@np.linalg.solve(P,np.array(S,float)@P)@np.linalg.inv(D)
O,R=cross(T),cross(U)
K=np.diag([1-reps[j]/(2*ca) for j in dims])
def parity(a):return (-1)**sum(x>y for x,y in it.combinations(a,2))
@lru_cache(None)
def reorder(active,sp):
 order=active+sp;n=len(order)
 if n<3:return np.ones((1,1))
 if n==3:return np.array([[parity(order)]],float)
 # Adjacent leg swaps in normalized pair channel basis. Swaps
 # (0,1),(2,3) both R, (1,2) O.
 a=sorted(order);M=np.eye(5)
 for j,x in enumerate(order):
  k=a.index(x)
  while k>j:
   M=(O if k-1==1 else R)@M;a[k-1],a[k]=a[k],a[k-1];k-=1
 assert a==list(order) and np.allclose(M.T@M,np.eye(5))
 return M
def local0(old,new,s):
 na=sum(old)+s;nb=sum(new)+s
 if na not in [0,2,3,4] or nb not in [0,2,3,4]:raise ValueError()
 M=np.zeros((5 if nb==4 else 1,5 if na==4 else 1))
 if any(a==b==0 for a,b in zip(old,new)):return M
 if old==new==(1,1):
  if s==2:return K.copy()
  M[0,0]=1 if s==0 else .5
 elif {old,new}=={(0,0),(1,1)}:M[0,0]=np.sqrt(d)
 elif {old,new}=={(1,0),(0,1)}:M[0,0]=1
 elif new==(1,1) and sum(old)==1:
  M[1 if s==2 else 0,0]=1 if old==(1,0) else -1
 elif old==(1,1) and sum(new)==1:
  M[0,1 if s==2 else 0]=-1 if new==(1,0) else 1
 return M
@lru_cache(None)
def local(act,sp,old,new):
 A=reorder(tuple(j for j,v in zip(act,old) if v),sp)
 B=reorder(tuple(j for j,v in zip(act,new) if v),sp)
 return B.T@local0(old,new,len(sp))@A
# Hermiticity: local matrices transpose with (-1)^number of staying
# occupied active edges. Each staying gauge link touches two vertices.
for s in range(3):
 valid=[a for a in it.product([0,1],repeat=2) if sum(a)+s in [0,2,3,4]]
 for a,b in it.product(valid,repeat=2):
  M=local0(a,b,s);assert np.allclose(M,(-1)**sum(x*y for x,y in zip(a,b))*local0(b,a,s).T)
# Each link multiplication D^adj projected to |0>,sqrt(d)D_ab.
# Vacuum<->adj uses delta/sqrt(d); occupied uses f f / ca
# because unique adjoint channel and normalized CG f/sqrt(ca).
def solve(edges,faces,N,matter=False,static=(),gs=(.25,1,3,10)):
 E=len(edges);bitsN=E+N*matter;st={v:bitsN+i for i,v in enumerate(static)}
 at=[tuple([i for i,e in enumerate(edges) if v in e]+([E+v] if matter else [])+([st[v]] if v in st else [])) for v in range(N)]
 assert max(map(len,at))<=4
 states=[];groups={}
 for mask in range(1<<bitsN):
  b=tuple((mask>>i)&1 for i in range(bitsN))+(1,)*len(st)
  val=[sum(b[i] for i in a) for a in at]
  if 1 in val:continue
  group=list(it.product(*(range(5) if v==4 else range(1) for v in val)))
  groups[b]=(len(states),group,{v:i for i,v in enumerate(group)})
  states.extend((b,v) for v in group)
 print('geometry vertices',N,'links',E,'matter',matter,'static',static,'occupancies',len(groups),'states',len(states),flush=True)
 def term(active,updates,normal):
  rows=[];cols=[];data=[]
  for b,(start,G,_) in groups.items():
   for update in updates(b):
    z=list(b)
    for j,v in update:z[j]=v
    z=tuple(z);other=groups.get(z)
    if other is None:continue
    dest,H,ix=other;fac=normal(b,z)
    if not fac:continue
    Ms=[]
    for v,act in enumerate(active):
     if act:
      sp=tuple(i for i in at[v] if i not in act and b[i])
      A=tuple(b[i] for i in act);B=tuple(z[i] for i in act)
      Ms.append(local(act,sp,A,B))
     else:Ms.append(np.eye(5 if sum(b[i] for i in at[v])==4 else 1))
    for j,old in enumerate(G):
     opts=[[(i,m[i,k]) for i in range(m.shape[0]) if abs(m[i,k])>1e-13] for m,k in zip(Ms,old)]
     for opt in it.product(*opts):
      new=tuple(i for i,x in opt);amp=fac*np.prod([x for i,x in opt])
      if abs(amp)>1e-14:rows.append(dest+ix[new]);cols.append(start+j);data.append(amp)
  W=coo_matrix((data,(rows,cols)),shape=(len(states),)*2).tocsr()
  assert np.linalg.norm((W-W.T).data)<1e-8
  return W
 W=coo_matrix((len(states),)*2).tocsr()
 for face in faces:
  act=[tuple(i for i in face if v in edges[i]) for v in range(N)]
  assert all(len(a) in [0,2] for a in act)
  def upd(b):return [tuple(zip(face,z)) for z in it.product([0,1],repeat=len(face))]
  w=term(act,upd,lambda b,z:d**(-.5*sum(b[i]!=z[i] for i in face)))
  if not static:
   assert abs(np.linalg.norm(w[:,0].toarray())-1)<1e-10
  W+=w
 M=coo_matrix(W.shape).tocsr()
 if matter:
  for i,(a,b) in enumerate(edges):
   act=[(i,E+v) if v in (a,b) else () for v in range(N)]
   def upd(x):return [[(i,z),(E+a,1-x[E+a]),(E+b,1-x[E+b])] for z in [0,1]]
   M+=term(act,upd,lambda b,z:d**(-.5*(1+int(b[i]!=z[i]))))
 l=np.array([sum(b[:E]) for b,v in states]);m=np.array([sum(b[E:bitsN]) for b,v in states]);four=np.array([any(sum(b[i] for i in a)==4 for a in at) for b,v in states])
 rng=np.random.default_rng(248)
 results=[]
 for g in gs:
  H=diags(l+1.5*m)-g*W-(.35 if matter else 0)*M
  ev,V=eigsh(H,k=3,which='SA',v0=rng.normal(size=len(states)),tol=1e-10)
  o=np.argsort(ev);p=abs(V[:,o[0]])**2
  assert np.linalg.norm(H@V[:,o[0]]-ev[o[0]]*V[:,o[0]])<1e-7
  ans=(ev[o[0]],ev[o[1]]-ev[o[0]],p@l,p@m,p@four);results.append(ans)
  print('g',g,'ground,gap,links,matter,four-valence',ans,flush=True)
 return np.array(results)
# 2x2 torus of primitive FCC plane with two parallel links per
# coordinate direction. Four plaquettes use distinct link identities.
pos=list(it.product(range(2),repeat=2));ix={v:i for i,v in enumerate(pos)}
edges=[(i,ix[((x+1)%2,y)]) for i,(x,y) in enumerate(pos)]+[(i,ix[(x,(y+1)%2)]) for i,(x,y) in enumerate(pos)]
faces=[(i,4+ix[((x+1)%2,y)],ix[(x,(y+1)%2)],4+i) for i,(x,y) in enumerate(pos)]
solve(edges,faces,4)
# Square with matter at each vertex; two static adjoint sources
# increase valence to four at their sites, still exact invariant basis.
e=[(0,1),(1,2),(2,3),(3,0)];f=[(0,1,2,3)]
a=solve(e,f,4,True,(),(.25,1,3))
b=solve(e,f,4,True,(0,2),(.25,1,3))
print('opposite static source energies and excess occupancies',b-a)
print('PASS variable projected Haar links + matter with complete valence<=4 channels; not full gauge continuum')
