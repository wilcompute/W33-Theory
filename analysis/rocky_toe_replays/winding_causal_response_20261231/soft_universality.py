"""Conditional soft-graviton universality as quantitative graph Ward bound."""
import numpy as np,json
from itertools import product,combinations
from math import sqrt
pts=[v for v in product(range(3),repeat=4) if any(v) and next(x for x in v if x)==1]
def sp(a,b):return (a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])%3
edges=[(i,j) for i,j in combinations(range(40),2) if sp(pts[i],pts[j])==0];ed=set(edges)
lines=set()
for i,j in edges:
 line=tuple(k for k in range(40) if k in (i,j) or (tuple(sorted((i,k))) in ed and tuple(sorted((j,k))) in ed))
 assert len(line)==4;lines.add(line)
lines=sorted(lines);levi=[(i,40+j) for j,line in enumerate(lines) for i in line]
rng=np.random.default_rng(13161);res=[]
def graph_tests(name,n,es,weights):
 B=np.zeros((len(es),n))
 for r,(i,j) in enumerate(es):B[r,i]=1;B[r,j]=-1
 L=B.T@np.diag(weights)@B;a,V=np.linalg.eigh(L);rank=int(sum(a>1e-9));gap=float(a[n-rank])
 q=V[:,n-rank];co=B@q
 assert abs(np.dot(weights,co*co)-gap)<1e-10
 # Ward vector from exactly physical elastic scattering in the COM frame:
 # p_in=(E,p,0,0), p_out=(E,p cosθ,p sinθ,0). Transfer spatial.
 p=rng.uniform(.2,2,size=len(es));ang=rng.uniform(.2,2.8,size=len(es))
 transfer=np.stack((np.zeros(len(es)),p*(np.cos(ang)-1),p*np.sin(ang),np.zeros(len(es))),axis=1)
 scale=np.sqrt(np.sum(transfer**2,axis=1));tn=transfer/scale[:,None]
 err=0.;rat=0.
 for _ in range(60):
  g=rng.normal(size=n);perp=V[:,n-rank:]@(V[:,n-rank:].T@g)
  W=(B@g)[:,None]*tn*np.sqrt(weights)[:,None]
  R=np.sum(W*W);bound=R/gap;assert np.dot(perp,perp)<=bound+1e-9
  err=max(err,abs(R-g@L@g));rat=max(rat,np.dot(perp,perp)/bound)
 return dict(name=name,n=n,edges=len(es),rank=rank,gap=gap,ward_identity_error=err,max_bound_ratio=rat,extremal_ratio=float(np.dot(q,q)*gap/np.dot(weights,co*co)),spectrum={str(x):int(sum(np.isclose(a,x,atol=1e-8))) for x in sorted(set(np.round(a,8)))})
res.append(graph_tests('W33 point',40,edges,np.ones(len(edges))))
res.append(graph_tests('W33 Levi',80,levi,np.ones(len(levi))))
assert abs(res[0]['gap']-10)<1e-10 and abs(res[1]['gap']-(4-sqrt(6)))<1e-10
# Weak bond communicates two otherwise disconnected groups: coupling separation can be invisible at weak test weight.
es=[(i,j) for i,j in combinations(range(4),2)]+[(i,j) for i,j in combinations(range(4,8),2)]+[(3,4)]
for w in [0.,1e-4,.01,.1,1.]:
 out=graph_tests('two K4 bridge '+str(w),8,es,np.array([1.]*(len(es)-1)+[w]))
 out['sector_split_ward_sq']=4*w;res.append(out)
print(json.dumps(dict(controls=res,random_coupling_vectors=60*len(res),conditional_soft_Ward=True),indent=2))
