"""Five-state exceptional spin network with occupied-to-occupied
adjoint link channel. Local recouplings from delta and f tensors.
Exact selected E8 contractions, explicit SU2 control, not continuum."""
import numpy as np,itertools as it
from toe_20261211_e8_fcc_adjoint_link_plaquettes import f
d=248;C=60
# f stores twice the orthonormal structure constants.
rng=np.random.default_rng(12888);nz=np.argwhere(f)
for u,v,s in np.vstack([nz[rng.choice(len(nz),40,replace=False)],rng.integers(0,d,(40,3))]):
 a=f[:,:,u].astype(np.int32);b=f[:,:,v].astype(np.int32)
 assert int(np.sum((a.T@b)*f[:,:,s]))==2*C*int(f[u,v,s])
print('E8 adjoint Casimir recoupling identity checked on 80 components')
# link U_ab = |ab><0|+|0><ab| + lambda ad_a tensor ad_b / C
# convention f[a,old,new] at each endpoint. Both factors are skew,
# so occupied-to-occupied link block Hermitian.
# Vertex factor in order (two active edges, spectator if present).
# spectator 0: valid 00/11. spectator1: valid10/01/11.
def vertex(old,new,s,D):
 if any(a==b==0 for a,b in zip(old,new)):return 0.
 if s==0:
  if old==new==(1,1):return 1.
  if old==(0,0) and new==(1,1) or new==(0,0) and old==(1,1):return np.sqrt(D)
 else:
  if old==new==(1,1):return .5
  if old==(1,0) and new==(0,1) or old==(0,1) and new==(1,0):return 1.
  if old==(1,0) and new==(1,1):return 1.
  if old==(0,1) and new==(1,1):return -1.
  if new==(1,0) and old==(1,1):return -1.
  if new==(0,1) and old==(1,1):return 1.
 return 0.
# Independent direct SU2 contraction of every local transition.
F=np.zeros((3,3,3))
for p in it.permutations(range(3)):F[p]=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
def invariant(active,s,indices):
 inds=[x for x,a in zip(indices[:2],active) if a]+([indices[2]] if s else [])
 if len(inds)==0:return 1.
 if len(inds)==2:return (inds[0]==inds[1])/np.sqrt(3)
 if len(inds)==3:return F[tuple(inds)]/np.sqrt(6)
 return 0.
for s in [0,1]:
 states=[p for p in it.product([0,1],repeat=2) if sum(p)+s in [0,2,3]]
 for old,new in it.product(states,repeat=2):
  val=0.
  for a,c,e,k in it.product(range(3),it.product(range(3),repeat=sum(old)),it.product(range(3),repeat=sum(new)),range(3) if s else [0]):
   ci=iter(c);ei=iter(e);x=[next(ci) if b else 0 for b in old];y=[next(ei) if b else 0 for b in new]
   amp=invariant(old,s,x+[k])*invariant(new,s,y+[k])
   for j in range(2):
    if old[j] and new[j]:amp*=F[a,x[j],y[j]]/np.sqrt(2)
    elif old[j]:amp*=int(a==x[j])
    elif new[j]:amp*=int(a==y[j])
    else:amp=0
   val+=amp
  assert np.isclose(val,vertex(old,new,s,3)),(s,old,new,val,vertex(old,new,s,3))
edges=[(0,1),(0,2),(1,2),(0,3),(1,3)]
faces=[(0,1,2),(0,3,4)]
states=[p for p in it.product([0,1],repeat=5) if all(sum(p[i] for i,e in enumerate(edges) if v in e) in [0,2,3] for v in range(4))]
states=sorted(states,key=lambda p:(sum(p),p));assert len(states)==5
def odd(seq):return (-1)**sum(seq[i]>seq[j] for i in range(len(seq)) for j in range(i+1,len(seq)))
def plaquette(face,lam,D):
 W=np.zeros((5,5))
 for i,old in enumerate(states):
  for j,new in enumerate(states):
   if any(old[k]!=new[k] for k in range(5) if k not in face):continue
   amp=lam**sum(old[k] and new[k] for k in face)/D**1.5
   for v in set(x for k in face for x in edges[k]):
    act=[k for k in face if v in edges[k]];sp=[k for k,e in enumerate(edges) if v in e and k not in face]
    assert len(act)==2 and len(sp)<=1
    s=old[sp[0]] if sp else 0
    a=tuple(old[k] for k in act);b=tuple(new[k] for k in act)
    amp*=vertex(a,b,s,D)
    if s:
     if a==(1,1):amp*=odd(act+sp)
     if b==(1,1):amp*=odd(act+sp)
   W[j,i]=amp
 assert np.allclose(W,W.T)
 return W
print('occupancy basis',states)
E=np.diag([sum(s) for s in states])
for D in [3,248]:
 for lam in [0,1]:
  A,B=[plaquette(face,lam,D) for face in faces]
  assert np.isclose(A[0,1]+A[0,2],1)
  # all five state dynamics using the delta/f intertwiner sector
  for g in [1,3,10]:
   e,V=np.linalg.eigh(E-g*(A+B))
   print('d',D,'lambda',lam,'g',g,'ground',e[0],'gap',e[1]-e[0],'theta probability',abs(V[-1,0])**2)
  if D==248 and lam==1:print('E8 plaquette A',A.tolist())
# At a trivalent vertex f is an invariant; this subspace is invariant
# under these local contractions if adj tensor square has adj
# multiplicity1 (E8 standard decomposition). No higher valence considered.
print('PASS five-state dynamical recoupling, not a full FCC gauge vacuum')
