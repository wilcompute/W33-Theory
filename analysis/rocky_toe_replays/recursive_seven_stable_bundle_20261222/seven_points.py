import numpy as np,itertools,json
from collections import Counter
from native_graph import graph
A=abs(graph(3))>0;N=len(A)
cliques=sorted({tuple(sorted([a,b]+list(np.flatnonzero(A[a]&A[b])))) for a,b in itertools.combinations(range(N),2) if A[a,b]})
C=np.array([[int(not(set(a)&set(b))) for b in cliques] for a in cliques],dtype=np.int64)
q=3;L=[]
def canonical(w):
 w=tuple(int(x)%q for x in w);s=next(x for x in w if x);return tuple((x*pow(s,-1,q))%q for x in w)
for ps in itertools.combinations(range(4),2):
 free=[(i,j) for i in range(2) for j in range(ps[i]+1,4) if j not in ps]
 for v in itertools.product(range(q),repeat=len(free)):
  B=np.zeros((2,4),dtype=int)
  for i,p in enumerate(ps):B[i,p]=1
  for (i,j),x in zip(free,v):B[i,j]=x
  if (B[0,:2]@B[1,2:]-B[0,2:]@B[1,:2])%q:continue
  L.append({canonical(np.array(z)@B%q) for z in itertools.product(range(q),repeat=2) if any(z)})
points=[]
for c in cliques:
 p=set.intersection(*(L[i] for i in c));assert len(p)==1;points.append(next(iter(p)))
assert len(set(points))==40
P=np.array(points);B=(P[:,:2]@P[:,2:].T-P[:,2:]@P[:,:2].T)%3
assert np.array_equal(C,(B!=0).astype(int))
G=[sum(1<<j for j in range(N) if C[i,j]) for i in range(N)]
sets=[]
def search(mask,p):
 if len(mask)==7:sets.append(mask);return
 while p:
  bit=p&-p;v=bit.bit_length()-1;p^=bit;search(mask+(v,),p&G[v])
search(tuple(),(1<<N)-1)
def dep3(a,b,c):
 x=P[[a,b,c]]
 return all(round(np.linalg.det(x[:,k]))%3==0 for k in itertools.combinations(range(4),3))
dep={t:dep3(*t) for t in itertools.combinations(range(N),3)}
hist=Counter();degree=Counter();examples={}
for S in sets:
 d=[t for t in itertools.combinations(S,3) if dep[t]]
 ds=tuple(sorted(sum(v in t for t in d) for v in S))
 hist[len(d)]+=1;degree[ds]+=1;examples.setdefault(ds,dict(points=S,dependent=d))
S=sets[0];M=B[np.ix_(S,S)]
def eqperm(perm):
 X=M[np.ix_(perm,perm)];g=np.ones(7,dtype=int)
 for i in range(1,7):g[i]=(X[0,i]*M[0,i])%3
 return np.array_equal((g[:,None]*M*g[None,:])%3,X)
aut=[p for p in itertools.permutations(range(7)) if eqperm(p)]
def order(p):
 a=tuple(range(7));b=p;n=1
 while b!=a:b=tuple(p[i] for i in b);n+=1
 return n
first=dict(seven_sets=len(sets),dependent_triples=dict(hist),degree_profiles={str(k):v for k,v in degree.items()},examples={str(k):v for k,v in examples.items()},representative_switching_group=len(aut),orders=dict(Counter(order(p) for p in aut)))
# Coordinate proof checks of the two ternary sectors on every seven-set.
def span(a,b):
 return {canonical(s*P[a]+t*P[b]) for s,t in itertools.product(range(3),repeat=2) if s or t}
def sp(a,b):
 a=np.array(a);b=np.array(b)
 return int((a[:2]@b[2:]-a[2:]@b[:2])%3)
count=0;omitted_hist=Counter()
for S in sets:
 ds=[t for t in itertools.combinations(S,3) if dep[t]]
 l,m=ds
 u=next(iter(span(*l[:2])-{points[x] for x in l}))
 v=next(iter(span(*m[:2])-{points[x] for x in m}))
 x=next(iter(set(S)-set(l)-set(m)))
 assert all(sp(u,P[i])==0 for i in m) and all(sp(v,P[i])==0 for i in l)
 M=B[np.ix_(l,m)]
 assert all((M[i,j]*M[0,0]-M[i,0]*M[0,j])%3==0 for i in range(3) for j in range(3))
 ab={canonical(s*np.array(u)+t*np.array(v)) for s,t in itertools.product(range(3),repeat=2) if s or t}
 omitted_hist[(sp(u,v),points[x] in ab)]+=1;count+=1
out=dict(count=count,rank_one_cross_pairing=True,omitted_directions_hist={str(k):v for k,v in omitted_hist.items()})
print(json.dumps(dict(census=first,coordinates=out),indent=2))
