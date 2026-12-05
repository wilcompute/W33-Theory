"""Local flat polygon flip charts on cyclic links, with integer wrap diagnostic."""
import numpy as np,itertools as it,json
from pathlib import Path

def run(n):
 def triang(v):
  if len(v)<3:return [frozenset()]
  return [a|b|{(v[0],v[j],v[-1])} for j in range(1,len(v)-1) for a in triang(v[:j+1]) for b in triang(v[j:])]
 ts=triang(tuple(range(n)));bd=[(i,i+1) for i in range(n-1)]+[(0,n-1)];charts=[]
 for t in ts:
  faces=sorted(t,key=lambda x:x[1]);assert [x[1] for x in faces]==list(range(1,n-1))
  es=bd+sorted({e for f in faces for e in it.combinations(f,2)}-set(bd));B=np.zeros((n,len(es)),int);C=np.zeros((len(es),n-2),int)
  for j,(a,b) in enumerate(es):B[a,j]=-1;B[b,j]=1
  for j,(a,b,c) in enumerate(faces):
   for e,s in [((a,b),1),((b,c),1),((a,c),-1)]:C[es.index(e),j]=s
  M=np.column_stack([np.eye(len(es),dtype=int)[:,:n-1],C]);I=np.rint(np.linalg.inv(M)).astype(int)
  assert np.array_equal(M@I,np.eye(len(es))) and not np.any(B@C)
  charts.append((es,B,M,I))
 edges=[];changed=0
 for i,j in it.combinations(range(len(ts)),2):
  a,B,M,I=charts[i];b,D,N,J=charts[j];old=set(a)-set(b);new=set(b)-set(a)
  if len(old)!=1:continue
  edges.append((i,j));T=N@I;assert np.array_equal(D@T,B) and np.array_equal(M@J@T,np.eye(len(a)))
  old=next(iter(old));new=next(iter(new));quad=set(old+new)
  assert len(quad)==4
  for e in set(a)&set(b):assert np.array_equal(T[:,a.index(e)],np.eye(len(b),dtype=int)[:,b.index(e)])
  assert all(set(e)<=quad for e,k in zip(b,T[:,a.index(old)]) if k)
  assert abs(T[b.index(new),a.index(old)])==1
  if n==6:
   labels=np.array(list(it.product(range(3),repeat=n-2)));m=(labels@M[:,n-1:].T+1)%3-1;v=(m@T.T+1)%3-1
   assert len({tuple(x) for x in v})==3**(n-2) and not np.any(v@D.T%3)
   changed+=int(np.sum(np.all(m@B.T==0,axis=1)&~np.all(v@D.T==0,axis=1)))
 faces=[]
 for ds in it.combinations(sorted(set(e for es,*_ in charts for e in es if e not in bd)),n-5):
  ids=[i for i,(es,*_) in enumerate(charts) if set(ds)<=set(es)]
  if len(ids) not in (4,5):continue
  adj={i:[j for j in ids if tuple(sorted((i,j))) in edges] for i in ids}
  if not all(len(x)==2 for x in adj.values()):continue
  path=[ids[0],adj[ids[0]][0]]
  while len(path)<len(ids):path.append(next(j for j in adj[path[-1]] if j not in path))
  P=np.eye(2*n-3,dtype=int)
  for i,j in zip(path,path[1:]+path[:1]):P=charts[j][2]@charts[i][3]@P
  assert np.array_equal(P,np.eye(2*n-3,dtype=int));faces.append(len(ids))
 return dict(n=n,triangulations=len(ts),flips=len(edges),pentagons=faces.count(5),squares=faces.count(4),cyclic_neutral_dimension_3=3**(n-2),integer_neutral_to_wrapped_count_upper_orientation=changed if n==6 else None)
if __name__=='__main__':
 x=[run(n) for n in (5,6,7,8)];print(json.dumps(x,indent=2));(Path(__file__).resolve().parents[1]/'data/toe_20261204_cyclic_flip.json').write_text(json.dumps(x,indent=2)+'\n')
