import itertools,json
from collections import Counter
n=7;E=list(itertools.combinations(range(n),2));eid={e:i for i,e in enumerate(E)}
def edge(a,b):return 1<<eid[tuple(sorted((a,b)))]
def tri(a,b,c):return edge(a,b)^edge(b,c)^edge(c,a)
faces={tuple(sorted((i%7,(i+1)%7,(i+3)%7))) for i in range(7)}|{tuple(sorted((i%7,(i+2)%7,(i+3)%7))) for i in range(7)}
def reduce(x,P):
 for b in sorted(P,reverse=True):
  if x>>b&1:x^=P[b]
 return x
P={}
for t in sorted(faces):
 r=reduce(tri(*t),P)
 if r:P[r.bit_length()-1]=r
classes=Counter();directions=[]
for t in itertools.combinations(range(n),3):
 r=reduce(tri(*t),P);classes[r]+=1
 if r and r not in directions:directions.append(r)
assert len(P)==13 and sorted(classes.values())==[7,7,7,14] and classes[0]==14 and directions[0]^directions[1]^directions[2]==0
route=Counter()
for a,b in E:
 for c in range(n):
  if c in (a,b):continue
  route[reduce(edge(a,b)^edge(a,c)^edge(c,b),P)]+=1
assert route[0]==42 and sorted(route.values())==[21,21,21,42]
# dual cocycle distance and explicit logical cycles over F2 with matter fixed.
# Add vertex cutspace to quotient cocycles.
S={};vertex_rows=[sum(edge(a,b) for b in range(n) if b!=a) for a in range(n)]
for v in vertex_rows:
 r=reduce(v,S)
 if r:S[r.bit_length()-1]=r
min_dual=None
for k in range(1,8):
 for es in itertools.combinations(range(21),k):
  z=sum(1<<i for i in es)
  if all((z&tri(*t)).bit_count()%2==0 for t in faces) and reduce(z,S):
   min_dual=k;break
 if min_dual:break
assert min_dual==6
print(json.dumps(dict(faces=len(faces),E=len(E),rank_face=len(P),cycle_rank=15,logical_cycle_rank=2,triangle_class_census={str(k):v for k,v in classes.items()},two_step_vs_direct=route,dual_distance=min_dual,phase_repeated_topological_dZ=3*min_dual,topological_dX=3),indent=2))
