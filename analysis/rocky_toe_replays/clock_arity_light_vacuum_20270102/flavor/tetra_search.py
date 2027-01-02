"""Complete finite tetraquadric line-charge candidate search at symmetric Kahler ray.
c2(V)<=c2(T) enforces total norm<=48; no arbitrary coefficient cutoff."""
import itertools,json,collections,math
import numpy as np
def idx(k):return 2*sum(k[i]*k[j]*k[l]for i,j,l in itertools.combinations(range(4),3))+2*sum(k)
def norm(k):return sum(x*x for x in k)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
# component <=sqrt48, total sum zero. all admissible vectors in bound.
pool={c:[]for c in [-8,-4,0]}
for a,b,c in itertools.product(range(-6,7),repeat=3):
 k=(a,b,c,-a-b-c);i=idx(k)
 if norm(k)<=48 and i in pool:pool[i].append(k)
def canonical_geom(K):
 return min(tuple(tuple(k[j]for j in p)for k in K)for p in itertools.permutations(range(4)))
def run(typ):
 if typ==0:
  ten=[-8,-4,0,0,0];pairidx={(0,4):-4,(1,4):-8};Hu=(0,1);Hd=(2,3)
 else:
  ten=[-4,-4,-4,0,0];pairidx={(0,1):-4,(0,2):-4,(1,2):-4};Hu=(0,1);Hd=(3,4)
 out=set();counts=collections.Counter()
 def visit(K,N):
  i=len(K)
  if i==4:
   k=neg(tuple(sum(v[j]for v in K)for j in range(4)))
   if idx(k)!=ten[4] or norm(k)+N>48:return
   if any(idx(add(x,k))!=pairidx.get((j,4),0)for j,x in enumerate(K)):return
   L=K+[k];S=N+norm(k);c2=[S-2*sum(v[j]**2 for v in L)for j in range(4)]
   if max(c2)>24:return
   counts['index_anomaly']+=1;out.add(canonical_geom(L));return
  for k in pool[ten[i]]:
   if norm(k)+N>48:continue
   if any(idx(add(x,k))!=pairidx.get((j,i),0)for j,x in enumerate(K)):continue
   # symmetry among first three equal ten labels; only for typ1 Hu choice first2,
   # retain labeled Hu/Hd; canonicalize geometry only.
   visit(K+[k],N+norm(k))
 visit([],0)
 return dict(type=typ,ten=ten,pair_idx={str(k):v for k,v in pairidx.items()},Hu=Hu,Hd=Hd,counts=dict(counts),candidates=sorted(out))
out=dict(pool_sizes={k:len(v)for k,v in pool.items()},results=[run(0),run(1)])
print(json.dumps(out,indent=2))
