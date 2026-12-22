import itertools,json
from collections import Counter
def analyze(v,F):
 E=Counter();ori=Counter();edges=[]
 for f in F:
  e=[tuple(sorted((a,b))) for a,b in zip(f,f[1:]+f[:1])]
  E.update(e);ori.update(zip(f,f[1:]+f[:1]));edges.append(set(e))
 assert all(x==2 for x in E.values()) and all(ori[a,b]==ori[b,a]==1 for a,b in E)
 # manifold vertex link is connected circle
 for x in range(v):
  L=[]
  for f in F:
   if x in f:
    i=f.index(x);L.append((f[i-1],f[(i+1)%len(f)]))
  ns=set(sum((list(e) for e in L),[]));deg=Counter(sum((list(e) for e in L),[]))
  assert all(d==2 for d in deg.values())
  vis={next(iter(ns))}
  while True:
   old=len(vis)
   for a,b in L:
    if a in vis or b in vis:vis.update((a,b))
   if len(vis)==old:break
  assert vis==ns
 dual=[len(a&b) for a,b in itertools.combinations(edges,2)]
 return dict(V=v,E=len(E),F=len(F),chi=v-len(E)+len(F),complete_vertices=len(E)==v*(v-1)//2,complete_face_adjacency=all(x==1 for x in dual),face_intersection_hist=dict(Counter(dual)))
T=[(0,1,2),(0,3,1),(0,2,3),(1,3,2)]
K5=[tuple((i+t)%5 for t in (0,1,3,2)) for i in range(5)]
# oriented Csaszar faces two cyclic families, with opposite orientations.
Cs=[tuple((i+t)%7 for t in (0,1,3)) for i in range(7)]+[tuple((i+t)%7 for t in (0,3,2)) for i in range(7)]
print(json.dumps(dict(tetrahedron=analyze(4,T),abstract_K5=analyze(5,K5),Csaszar=analyze(7,Cs)),indent=2))
