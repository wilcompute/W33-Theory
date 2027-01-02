import itertools as it, numpy as np, json, math, sys
from collections import Counter
from functools import lru_cache
B=int(sys.argv[1]) if len(sys.argv)>1 else 6
pairs=list(it.combinations(range(4),2));triples=list(it.combinations(range(4),3))
def idx(v):return 2*(sum(v)+sum(math.prod(v[i]for i in t)for t in triples))
def add(v,w):return tuple(a+b for a,b in zip(v,w))
def neg(v):return tuple(-a for a in v)
def amb(v):
 if -1 in v:return(None,0)
 return sum(a<=-2 for a in v),math.prod(abs(a+1)for a in v)
def H(v,q):
 a,b=amb(v),amb(tuple(x-2 for x in v));return (a[1]if a[0]==q else 0)+(b[1]if b[0]==q+1 else 0)
pool={k:[]for k in (-8,-4,0)}
for v in it.product(range(-B,B+1),repeat=4):
 n=idx(v)
 if n in pool:pool[n].append(v)
P=set(pool[0])
@lru_cache(None)
def compat(v,desired,t):
 return tuple(w for w in pool[t]if idx(add(v,w))==desired)
def c2(K):return tuple(-2*sum(v[j]*v[k]for v in K for j,k in pairs if i not in (j,k))for i in range(4))
def canonical(K):return min(tuple(tuple(v[j]for j in p)for v in K)for p in it.permutations(range(4)))
# rank-three K implies single null slope beta. Necessary beta>0, beta_i<sum beta/2.
def slope(K):
 A=np.array(K,dtype=float);_,s,V=np.linalg.svd(A)
 rank=sum(s>1e-8)
 if rank>3:return None
 if rank<3:
  from scipy.optimize import linprog
  # strict inequalities via margin z. beta_i>z and beta_i<1/2-z, sum=1
  c=np.array([0,0,0,0,-1.]); ineq=np.vstack([np.c_[-np.eye(4),np.ones(4)],np.c_[np.eye(4),np.ones(4)]])
  rhs=np.r_[np.zeros(4),np.full(4,.5)]
  eq=np.vstack([np.c_[A,np.zeros(5)],[[1,1,1,1,0]]])
  rr=linprog(c,A_ub=ineq,b_ub=rhs,A_eq=eq,b_eq=[0]*5+[1],bounds=[(None,None)]*5,method='highs')
  if not rr.success or rr.x[-1]<1e-9:return None
  return rank,rr.x[:4].tolist()
 w=V[-1];w=w/w.sum() if abs(w.sum())>1e-12 else w
 if min(w)<1e-8 or max(w)>.5-1e-8:return None
 return rank,w.tolist()
def run(typ):
 if typ==0:T=[-8,-4,0,0,0];D={(0,4):-4,(1,4):-8};Hu=(0,1);Hd=(2,3)
 else:T=[-4,-4,-4,0,0];D={(0,1):-4,(0,2):-4,(1,2):-4};Hu=(0,1);Hd=(3,4)
 order=(0,1,4,2,3) if typ==0 else (0,1,2,3,4)
 K=[None]*5;cnt=Counter();seen=set();good=[];higgs_candidates=Counter();anomaly_orbits=set()
 def visit(j):
  i=order[j]
  if j==4:
   w=neg(tuple(sum(v[k] for v in K if v is not None)for k in range(4)))
   if w not in P:return
   if any(idx(add(v,w))!=D.get(tuple(sorted((i,l))),0)for l,v in enumerate(K)if v is not None):return
   K[i]=w;cnt['index']+=1
   if max(c2(K))<=24:
    cnt['anomaly']+=1
    anomaly_orbits.add(canonical(K));higgs_candidates[(H(add(K[Hu[0]],K[Hu[1]]),2),H(add(K[Hd[0]],K[Hd[1]]),1))]+=1
    if H(add(K[Hu[0]],K[Hu[1]]),2)>0 and H(add(K[Hd[0]],K[Hd[1]]),1)>0:
     cnt['Higgs_upper']+=1
     z=canonical(K)
     if z not in seen:
      seen.add(z);ss=slope(K)
      if ss is not None:
       cnt['positive_necessary_slope']+=1;good.append(dict(K=[list(v)for v in K],c2=c2(K),slope=ss))
   K[i]=None;return
  cand=pool[T[i]] if j==0 else set.intersection(*[set(compat(K[l],D.get(tuple(sorted((i,l))),0),T[i]))for l in order[:j]])
  for w in cand:
   # fix geometry orbit for initial vector
   if j==0 and tuple(sorted(w))!=w:continue
   K[i]=w;visit(j+1)
  K[i]=None
 visit(0)
 return dict(typ=typ,counts=dict(cnt),anomaly_orbits=len(anomaly_orbits),higgs_upper_counts={str(k):v for k,v in sorted(higgs_candidates.items())},candidates=good)
if __name__=='__main__':
 print(json.dumps(dict(box=B,pools={k:len(v)for k,v in pool.items()},results=[run(0),run(1)]),indent=2))
