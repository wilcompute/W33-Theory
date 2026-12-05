"""Exact combinatorial hexagon and tetraquadric extension controls."""
import itertools as it,collections as co,math,json
from pathlib import Path

def geometry():
 def triang(v):
  if len(v)<3:return [frozenset()]
  return [a|b|{(v[0],v[j],v[-1])} for j in range(1,len(v)-1) for a in triang(v[:j+1]) for b in triang(v[j:])]
 ts=triang(tuple(range(6)));assert len(ts)==14
 def diag(t):return frozenset(e for f in t for e in it.combinations(f,2) if e[1]-e[0] not in (1,5))
 ds=list(map(diag,ts));edges=[(i,j) for i,j in it.combinations(range(14),2) if len(ds[i]&ds[j])==2];assert len(edges)==21
 types=[]
 for t in ts:
  f=list(t);d=[sum(len(set(a)&set(b))==2 for b in f) for a in f];types.append('star' if max(d)==3 else 'path')
 assert co.Counter(types)=={'star':2,'path':12}
 cross=[(i,j) for i,j in edges if types[i]!=types[j]];assert len(cross)==6
 faces=[]
 for d in sorted(set.union(*map(set,ds))):
  ids=[i for i,t in enumerate(ds) if d in t];assert len(ids) in (4,5);faces.append(len(ids))
 assert co.Counter(faces)=={5:6,4:3}
 scan=[]
 for S in range(1,17):
  a=range(-S,S+1);d={x:2*S+1-abs(x) for x in a};star=sum(x**3 for x in d.values());path=sum(d[x]*d[y] for x in a for y in a if abs(x-y)<=S);diff=star-path
  assert 2*diff==sum((d[x]-d[y])**2 for x in a for y in a if abs(x-y)<=S)
  assert diff==S*(S+1)*(S*S+S+2)//4
  # The star center has no boundary edge: its coefficient can reach +/-2S.
  physical_star=sum(sum(abs(x-y)<=S for y in a)**3 for x in range(-2*S,2*S+1))
  assert physical_star-star==S*S*(S+1)**2//2
  assert physical_star-path==S*(S+1)*(3*S*S+3*S+2)//4
  scan.append(dict(S=S,face_box_star=star,path=path,face_box_difference=diff,physical_star=physical_star,physical_difference=physical_star-path))
 return dict(triangulations=len(ts),edges=len(edges),tree_types=dict(co.Counter(types)),cross_type_edges=cross,face_sizes=dict(co.Counter(faces)),scan=scan)

def amb(k):
 if -1 in k:return -1,0,0
 dims=[];traces=[]
 for n in k:
  a=range(n+1) if n>=0 else range(n+1,0)
  dims.append(len(a));traces.append(sum((-1)**(j%2) for j in a))
 return sum(n<0 for n in k),math.prod(dims),math.prod(traces)

def coh(k):
 a,n,tr=amb(tuple(x-2 for x in k));b,m,ts=amb(k);h=[0]*5;trace=[0]*5
 if a==b and a>=0 and n and m:raise ValueError('multiplication rank needed')
 if b>=0:h[b]+=m;trace[b]+=ts
 if a>0:h[a-1]+=n;trace[a-1]+=tr
 return h[:4],trace[:4]

def bundle():
 M=[(-2,0,0,3),(0,1,1,-2),(2,-1,-1,-1)];assert not any(map(sum,zip(*M)))
 h=[coh(k) for k in M];assert [x[0] for x in h]==[[0,4,6,0],[0,4,0,0],[0,0,8,0]] and all(not any(x[1]) for x in h)
 ext={str((j,i)):coh(tuple(a-b for a,b in zip(M[i],M[j]))) for i,j in it.permutations(range(3),2)}
 assert all(not any(x[1]) for x in ext.values());assert [ext[str(x)][0][1] for x in [(0,1),(2,0),(2,1)]]==[48,60,6];assert ext[str((2,1))][0][2]==0
 c2=[-2*sum(sum(k[j]*k[l] for j,l in it.combinations([i for i in range(4) if i!=m],2)) for k in M) for m in range(4)];assert c2==[0,22,22,4]
 t=(99,200,200,199);w=[sum(t[j]*t[l] for j,l in it.combinations([i for i in range(4) if i!=m],2)) for m in range(4)];s=[4*sum(a*b for a,b in zip(k,w)) for k in M];assert s==[-1600,-2392,3992]
 assert ext[str((1,0))][0][1]==ext[str((1,2))][0][1]==ext[str((0,2))][0][1]==0
 return dict(line_degrees=M,cohomology=h,extensions=ext,c2=c2,remainder=[24-x for x in c2],slopes_numerator=s,slopes_denominator=10000,quotient_cohomology=[0,4,7,0])
if __name__=='__main__':
 r=dict(geometry=geometry(),bundle=bundle());print(json.dumps(r,indent=2));(Path(__file__).resolve().parents[1]/'data/toe_20261204_hexagon_vectorlike.json').write_text(json.dumps(r,indent=2)+'\n')
