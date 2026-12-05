"""Build bounded-check CW fillings of the balanced 994-edge ternary torus."""
from itertools import combinations,permutations
from collections import Counter,defaultdict,deque
from pathlib import Path
import argparse,json
BASE=json.loads(Path(__file__).with_name('designs.json').read_text())
E=list(combinations(range(15),2))
T=[tuple(sorted((r+x)%15 for x in (0,p[0],p[0]+p[1],7))) for r in range(15) for p in permutations((1,2,4))]
tri=sorted({t for tet in T for t in combinations(tet,3)})
def edges(p):return list(zip(p,p[1:]+p[:1]))
def ek(a,b):return tuple(sorted((a,b)))
class Code:
 def __init__(self):
  self.v=15
  self.E=set();self.F=[];self.deg=Counter()
  path={}
  for (a,b),z in zip(E,BASE['irregular4']):
   q=self.path(a,b,int(z)+9)
   path[a,b]=q;path[b,a]=q[::-1]
  self.path0=path;self.diskdata=[]
  self.oldE=set(self.E);self.oldV=self.v
  self.oldF=[sum((path[a,b][:-1] for a,b in edges(list(t))),[]) for t in tri]
  assert len(self.E)==994 and self.v==904
 def vert(self):
  j=self.v;self.v+=1;return j
 def edge(self,a,b):
  assert a!=b and ek(a,b) not in self.E
  self.E.add(ek(a,b));self.deg[a]+=1;self.deg[b]+=1
 def path(self,a,b,L):
  q=[a,*[self.vert() for _ in range(L-1)],b]
  for i,j in zip(q,q[1:]):self.edge(i,j)
  return q
 def exact(self,P,target):
  # Use the old integral wraparound cochain, supported on 28 segment edges.
  if not hasattr(self,'fixed28'):
   cursor=iter((1,4,4,5,4,4,5,3,4,4,5,3,5,4,3,3,5,3,5,3,4,4,5,3,4,5,3,7))
   self.fixed28={}
   for a,b in E:
    if b-a>7 and b+(a-b)%15>=15:
     R=self.path0[a,b]; k=next(cursor)
     assert 1<=k<len(R)-2
     c,d=R[k:k+2]
     self.fixed28[ek(c,d)]=(-1 if c<d else 1)
   assert len(self.fixed28)==28 and next(cursor,None) is None
  I=[i for i,(a,b) in enumerate(edges(P)) if ek(a,b) in self.fixed28]
  assert len(I) in (0,2)
  # Simultaneously pack the two active edges into one sector of a geodesic tripod.
  # New links will then carry zero cochain, rather than requiring a separate chord.
  N=len(P); best=None
  for i0,j0,k0 in combinations(range(N),3):
   ids=(i0,j0,k0)
   if any(P[t]<15 or self.deg[P[t]]>=14 for t in ids):continue
   if I and sum(all((x-p)%N<(q-p)%N for x in I) for p,q in zip(ids,ids[1:]+ids[:1]))!=1:continue
   a,b,c=j0-i0,k0-j0,N-k0+i0
   if max(a,b,c)*2>=N:continue
   D=[(a+c-b)//2,(a+b-c)//2,(b+c-a)//2]
   for d in range(3):
    R=[max(1,x+bool((N%2) and q!=d)) for q,x in enumerate(D)]
    if not all(L<=R[p]+R[q]<=target-L for p,q,L in [(0,1,a),(1,2,b),(2,0,c)]):continue
    score=(sum(R),max(self.deg[P[t]] for t in ids),sum(self.deg[P[t]] for t in ids),i0,j0,k0,R)
    if best is None or score<best:best=score
  assert best is not None
  added,_,_,i0,j0,k0,R=best
  assert added==(len(P)+1)//2
  center=self.vert()
  A,B,C=[self.path(P[t],center,d) for t,d in zip((i0,j0,k0),R)]
  return [P[i0:j0]+B[:-1]+A[::-1][:-1],
          P[j0:k0]+C[:-1]+B[::-1][:-1],
          P[k0:]+P[:i0]+A[:-1]+C[::-1][:-1]]
 def validate_disk(self,old,cells,numE,numV):
  direction=lambda a,b:(1 if a<b else -1)
  counts=defaultdict(list); links=defaultdict(list)
  for S in cells:
   assert len(set(S))==len(S) and len(S)>=3
   for i,v in enumerate(S):
    a,b=S[i-1],S[(i+1)%len(S)]
    links[v].append((min(a,b),max(a,b)))
   for a,b in edges(S):
    counts[ek(a,b)].append(direction(a,b))
  boundary={ek(a,b):direction(a,b) for a,b in edges(old)}
  assert all(counts[e]==[d] for e,d in boundary.items())
  assert all(sorted(vals)==[-1,1] for e,vals in counts.items() if e not in boundary)
  assert len(counts)-len(boundary)==numE and len(links)-len(old)==numV
  assert len(links)-len(counts)+len(cells)==1
  for v,L in links.items():
   adj=defaultdict(set)
   for a,b in L:adj[a].add(b);adj[b].add(a)
   shown=set();stack=[next(iter(adj))]
   while stack:
    a=stack.pop()
    if a in shown:continue
    shown.add(a);stack.extend(adj[a]-shown)
   assert len(shown)==len(adj)
   deg=Counter(Counter(x for ab in L for x in ab).values())
   assert not(set(deg)-{1,2}) and deg[1]==(2 if v in old else 0)
 @staticmethod
 def disk_graph(P,sub):
  local=defaultdict(set)
  for S in sub:
   for a,b in edges(S):local[a].add(b);local[b].add(a)
  return {i:tuple(sorted(r)) for i,r in local.items()}
 @staticmethod
 def assert_isometry(P,local):
  for k,b in enumerate(P):
   d={b:0};stack=deque([b]);until=set(P)-{b}
   while until:
    a=stack.popleft()
    for j in local[a]:
     if j in d:continue
     d[j]=d[a]+1;stack.append(j);until.discard(j)
   assert all(d[a]==min((k-i)%len(P),(i-k)%len(P)) for i,a in enumerate(P))

 def fill(self):
  for P in self.oldF:
   a,b=len(self.E),self.v
   new=self.exact(P,22)
   self.validate_disk(P,new,len(self.E)-a,self.v-b)
   self.assert_isometry(P,self.disk_graph(P,new));self.F.extend(new)
  assert len(self.E)==994+sum((len(P)+1)//2 for P in self.oldF)==3552
  assert len(self.E)-994-(self.v-904)==len(self.F)-180
  def eval_on(a,b):return self.fixed28.get(ek(a,b),0)*(1 if a<b else -1)
  assert all(sum(eval_on(a,b) for a,b in edges(S))%3==0 for S in self.F)
  pp=tuple(edges([0,1,8]))
  assert sum(eval_on(u,v) for a,b in pp for u,v in zip(self.path0[a,b],self.path0[a,b][1:]))%3==1
  print('boundary sizes',sorted(Counter(map(len,self.oldF)).items()))
  print('V/E/F', self.v,len(self.E),len(self.F),'rX/rZ',self.v-1,len(self.E)-self.v-2,
        'X/Z maximum weights',max(self.deg.values()),max(map(len,self.F)),
        'exact dZ/dX',28,len(self.fixed28))
  print('weight-28 cocycle pairs nontrivially with old cycle (0,1,8)')
 def write(self,dest):
  idx={q:j for j,q in enumerate(sorted(self.E))}
  hx=[[] for _ in range(self.v)]
  for (a,b),j in idx.items():hx[a].append([j,2]);hx[b].append([j,1])
  hz=[[[idx[ek(a,b)],1 if a<b else 2] for a,b in edges(S)] for S in self.F]
  with open(dest,'w') as fo:json.dump(dict(n=len(idx),hx=hx,hz=hz),fo,separators=(',',':'))
def z_witness():
 q=Code()
 def v(i,j):
  k=(j-i)%15
  if k>7:return tuple(-a for a in v(j,i))
  return ((k>>1)&1,(k>>2)&1,(i+k)//15)
 for T in BASE['partition']:
  w=sum(len(q.path0[a,b])-1 for a,b in edges(T))
  c=tuple(sum(c)%3 for c in zip(*(v(a,b) for a,b in edges(T))))
  if w==28 and any(c):
   print('unchanged weight-28 logical Z triangle',T,'period',c,flush=True);return
 raise ValueError('No 28-edge witness')

if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--export');o=a.parse_args()
 z_witness();R=Code();R.fill()
 if o.export:R.write(o.export)
