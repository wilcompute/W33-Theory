"""Closed active/blank birth-hop-death histories: parity detects graph bipartiteness."""
import itertools as it,json,collections,math
def graph_properties(n,edges):
 adj=[[] for _ in range(n)]
 for a,b in edges:adj[a].append(b);adj[b].append(a)
 color={0:0};q=[0];bip=True
 for a in q:
  for b in adj[a]:
   if b not in color:color[b]=1-color[a];q.append(b)
   elif color[b]==color[a]:bip=False
 return len(q)==n,bip
def holonomy(n,edges):
 initial=(0,tuple(range(n)))
 seen={initial}; q=collections.deque([initial]);vac=set()
 while q:
  mask,p=q.popleft()
  if mask==0:vac.add(p)
  for a,b in edges:
   bits=((mask>>a)&1,(mask>>b)&1); r=p
   if bits[0]!=bits[1]:
    z=list(p);z[a],z[b]=z[b],z[a];r=tuple(z)
   y=(mask^(1<<a)^(1<<b),r)
   if y not in seen:seen.add(y);q.append(y)
 return vac,len(seen)
def parity(p):return sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))%2
cases=[]
for n in range(2,7):
 all_edges=list(it.combinations(range(n),2))
 if n<=5:
  graphs=([e for j,e in enumerate(all_edges) if mask>>j&1] for mask in range(1<<len(all_edges)))
 else:
  graphs=[[(i,i+1) for i in range(n-1)],[(0,i) for i in range(1,n)],[(i,(i+1)%n) for i in range(n)],all_edges,
          [(i,j) for i in range(3) for j in range(3,6)],[(i,(i+1)%n) for i in range(n)]+[(0,2)]]
 for edges in graphs:
  connected,b=graph_properties(n,edges)
  if not connected:continue
  vac,states=holonomy(n,edges)
  assert len(vac)==math.factorial(n)//(2 if b else 1)
  assert (all(parity(p)==0 for p in vac))==b
  cases.append(dict(n=n,edges=len(edges),bipartite=b,holonomy_order=len(vac),reached_states=states))
# W(3,3) projective rays in F3^4; points connected if isotropic pairing zero (distinct).
pts=[]
for v in it.product(range(3),repeat=4):
 if any(v) and next(x for x in v if x)==1:pts.append(v)
assert len(pts)==40
def sp(v,w):return (v[0]*w[2]+v[1]*w[3]-v[2]*w[0]-v[3]*w[1])%3
edges={(i,j) for i,j in it.combinations(range(40),2) if sp(pts[i],pts[j])==0}
def adj(i,j):return tuple(sorted([i,j])) in edges
lines=set()
for i,j in edges:
 line=tuple(k for k in range(40) if k==i or k==j or (adj(i,k) and adj(j,k)))
 assert len(line)==4;lines.add(line)
ledges=[(i,40+j) for j,l in enumerate(sorted(lines)) for i in l]
assert len(lines)==40 and graph_properties(40,edges)==(True,False) and graph_properties(80,ledges)==(True,True)
print(json.dumps(dict(connected_cases=len(cases),bipartite_cases=sum(c['bipartite'] for c in cases),total_reached_states=sum(c['reached_states'] for c in cases),cases=cases,W33=dict(point_graph_order=str(math.factorial(40)),Levi_graph_order=str(math.factorial(80)//2),point_edges=len(edges),Levi_edges=len(ledges),point_graph_odd_cycle=True,Levi_graph_bipartite=True)),indent=2))
