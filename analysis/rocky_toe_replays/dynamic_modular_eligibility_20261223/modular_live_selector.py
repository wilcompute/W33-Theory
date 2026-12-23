"""Finite modular local rank certificates and coherent propagation on Csaszar."""
import json, numpy as np
from collections import Counter,deque
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
N=6**7;P=6**np.arange(7);x=np.arange(N,dtype=np.int64);p=(x[:,None]//P)%6
base=(1,3,2,6,4,5);edges=[(i,j) for i in range(7) for j in range(i+1,7)];ei={e:k for k,e in enumerate(edges)}
def eid(a,b):return ei[tuple(sorted((a,b)))]
def states(mask):
 L=[[(i+a)%7 for a in (base if not(mask>>i&1) else (base[0],)+base[:0:-1])] for i in range(7)]
 inv=[{j:k for k,j in enumerate(row)} for row in L]
 src=[];dst=[];out=np.zeros(N,np.int8)
 for i,j in edges:
  a,b=inv[i][j],inv[j][i];idx=np.flatnonzero((p[:,i]==a)&(p[:,j]==b));out[idx]+=1
  src.extend(idx.tolist());dst.extend((idx+P[i]*(1 if a<5 else -5)+P[j]*(1 if b<5 else -5)).tolist())
 G=csr_matrix((np.ones(len(src),np.int8),(src,dst)),shape=(N,N));R=G.T.tocsr()
 dead=np.zeros(N,bool);roots=np.flatnonzero(out==0);dead[roots]=True;q=deque(roots.tolist())
 while q:
  z=q.popleft()
  for k in R.indices[R.indptr[z]:R.indptr[z+1]]:
   if not dead[k]:dead[k]=True;q.append(int(k))
 return L,G,np.flatnonzero(~dead)
def star_orders(L,v):
 return [[eid(i,L[i][(int(v[i])+a)%6]) for a in range(6)] for i in range(7)]
def rank(L,v):
 orders=star_orders(L,v);pred=[set() for _ in edges];succ=[set() for _ in edges]
 for star in orders:
  for a,b in zip(star,star[1:]):pred[b].add(a);succ[a].add(b)
 todo=[a for a in range(21) if not pred[a]]
 r=[0]*21;seen=[]
 for a in todo:
  seen.append(a)
  for b in succ[a]:
   r[b]=max(r[b],r[a]+1);pred[b].remove(a)
   if not pred[b]:todo.append(b)
 if len(seen)<21:return None
 return r
def check(L,v,r,Q,M):
 for star in star_orders(L,v):
  dif=[(int(r[e])-int(r[star[0]]))%M for e in star];assert dif[0]==0 and all(a<b for a,b in zip(dif,dif[1:])) and dif[-1]<Q
def nexts(L,v):
 return [(i,j) for i,j in edges if L[i][int(v[i])]==j and L[j][int(v[j])]==i]
def step(L,v,r,e,Q,M):
 i,j=e;v=v.copy();r=r.copy();v[i]=(v[i]+1)%6;v[j]=(v[j]+1)%6;r[eid(i,j)]=(r[eid(i,j)]+Q)%M;return v,r
def lift_verify(L,v,r,Q,M):
 check(L,v,r,Q,M)
 orders=star_orders(L,v);ar=[[] for _ in edges]
 for star in orders:
  vals=[(int(r[e])-int(r[star[0]]))%M for e in star]
  for i in range(6):
   for j in range(i+1,6):
    a,b=star[i],star[j];d=vals[j]-vals[i];ar[a].append((b,d));ar[b].append((a,-d))
 T={0:int(r[0])};todo=[0]
 for a in todo:
  for b,d in ar[a]:
   v=T[a]+d
   if b not in T:T[b]=v;todo.append(b)
   else:assert T[b]==v
 assert len(T)==21 and all((T[a]-int(r[a]))%M==0 for a in range(21))
 return max(T.values())-min(T.values())
# exhaustive comparison of direct acyclicity and live status, all pointers for 5 masks
# Use C++ previous exhaustive census + test every state using compiled or Python sampled.
rng=np.random.default_rng(27);rows=[]
for mask in [0,1,3,7,11]:
 L,G,live=states(mask);live_set=set(live.tolist());hist=Counter();transitions=0;long_checks=0;max_span=0
 for z in rng.choice(N,size=3000,replace=False):
  assert (rank(L,p[z]) is not None)==(int(z) in live_set)
 for z in live:
  v=p[z].copy();r0=rank(L,v);assert r0 is not None
  depth=max(r0)+1;hist[depth]+=1
  # minimal local span bound may be smaller than global depth; uniform Q=21 fits.
  Q=21;M=3*Q;r=np.array(r0)
  for e in nexts(L,v):
   vv,rr=step(L,v,r,e,Q,M);check(L,vv,rr,Q,M)
   assert rank(L,vv) is not None
   # inverse update restores exact original local certificate.
   for i in e:vv[i]=(vv[i]-1)%6
   rr[eid(*e)]=(rr[eid(*e)]-Q)%M
   assert np.array_equal(vv,v) and np.array_equal(rr,r)
   transitions+=1
  # stress-test repeated arbitrary interleavings including many modulo wraps.
  for k in range(300):
   es=nexts(L,v);assert es
   e=es[int(rng.integers(len(es)))];v,r=step(L,v,r,e,Q,M)
   max_span=max(max_span,lift_verify(L,v,r,Q,M));long_checks+=1
 rows.append({'mask':mask,'live':len(live),'depth_histogram':dict(hist),'initial_live_local_transitions_verified':transitions,'long_modular_exchange_checks':long_checks,'max_lift_span_observed':max_span})
print(json.dumps({'Q':21,'M':63,'local_rank_dimension':63,'sampled_dead_live_acyclic_checks':15000,'rows':rows},indent=2))
