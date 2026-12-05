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
 def wheel(self,P,target):
  n=len(P)
  if n<=target:return [P]
  best=None
  for i,j,k in combinations(range(n),3):
   a,b,c=j-i,k-j,n-k+i
   if max(a,b,c)*2>=n:continue # all arc distances are strictly below one half
   anchors=[P[t] for t in (i,j,k)]
   if any(x<15 or self.deg[x]>=13 for x in anchors):continue
   # min radius sum; exact tripod when perimeter even, half-integer rounding otherwise.
   D=[(a+c-b)//2,(a+b-c)//2,(b+c-a)//2]
   feasible=[]
   for d,t in enumerate(D):
    R=[max(1,x+bool((n%2) and q!=d)) for q,x in enumerate(D)]
    if all(R[p]+R[q]>=L for p,q,L in [(0,1,a),(1,2,b),(2,0,c)]):
     W=(a+R[0]+R[1],b+R[1]+R[2],c+R[2]+R[0])
     if max(W)<n:feasible.append((max(W),sum(R),sum(x*x for x in W),max(self.deg[x] for x in anchors),sum(self.deg[x] for x in anchors),i,j,k,R))
   if feasible:
    z=min(feasible)
    if best is None or z<best:best=z
  assert best is not None,(n,target)
  _,_,_,_,_,i,j,k,lens=best
  center=self.vert()
  A,B,C=[self.path(P[t],center,d) for t,d in zip((i,j,k),lens)]
  P1=P[i:j]+B[:-1]+A[::-1][:-1]
  P2=P[j:k]+C[:-1]+B[::-1][:-1]
  P3=P[k:]+P[:i]+A[:-1]+C[::-1][:-1]
  return sum((self.wheel(q,target) for q in (P1,P2,P3)),[])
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
  if not I:return self.wheel(P,target)
  n=len(P); i,j=I
  if j-i>n/2:i,j=j,i+n
  arc=[P[k%n] for k in range(i,j+2)]
  rest=[P[k%n] for k in range(j+1,i+n+1)]
  s=len(arc)-1
  assert 2*s<=target and 2*s<=n
  C=self.path(arc[0],arc[-1],s)
  # The active face must retain both nonzero old edges in a single cell.
  return [arc[:-1]+C[::-1][:-1]]+self.wheel(rest[:-1]+C[:-1],target)
 def collar(self,P,target):
  n=len(P); m=(target-2)//2
  A=[j for j,x in enumerate(P) if x>=15]
  if m==3: A=A[::2]
  # Conservative anchoring if a sparser trial would skip too much.
  if not A or max((A[(q+1)%len(A)]-A[q])%n for q in range(len(A)))>m:
   A=[j for j,x in enumerate(P) if x>=15]
  arc=[(A[(q+1)%len(A)]-A[q])%n for q in range(len(A))]
  assert max(arc)<=m
  depth=(max(min((a-b)%n,(b-a)%n) for a in A for b in A)+1)//2
  cells=[]; old=P
  for layer in range(depth):
   new=[self.vert() for j in range(n)]
   for a,b in edges(new):self.edge(a,b)
   for j in A:self.edge(old[j],new[j])
   for a,d in zip(A,arc):
    p=[(a+x)%n for x in range(d+1)]
    cells.append([old[j] for j in p]+[new[j] for j in p[::-1]])
   old=new
  # Triangulate the inner polygon by alternating left/right ears. New chords,
  # except the already present initial closing boundary, join the two ends
  # remaining after each removal, so interior degree at the cap stays bounded.
  lo,hi=0,n-1; flag=False
  while hi-lo>2:
   if not flag:
    cells.append([old[lo],old[lo+1],old[hi]]);lo+=1
   else:
    cells.append([old[lo],old[hi-1],old[hi]]);hi-=1
   self.edge(old[lo],old[hi]);flag=not flag
  cells.append(old[lo:hi+1])
  return cells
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
 def x_witness(self):
  if hasattr(self,'fixed28'):
   assert all(sum(self.fixed28.get(ek(a,b),0)*(1 if a<b else -1) for a,b in edges(S))%3==0 for S in self.F)
   return len(self.fixed28)
  def voltage(i,j):
   t=(j-i)%15
   if t>7:return [-a for a in voltage(j,i)]
   return [(t>>1)&1,(t>>2)&1,(i+t)//15]
  def get_values(bits,character,pick):
   c={}
   for a,b in E:
    val=(sum(w*t for w,t in zip(voltage(a,b),bits))+character[b]-character[a])%3
    if val:
     Q=self.path0[a,b];u,v=Q[pick(Q)],Q[pick(Q)+1]
     c[ek(u,v)]=val if u<v else -val%3
   assert len(c)==28
   return c
  def extension(c):
   h=dict(c)
   for P,local in self.diskdata:
    D={P[0]:0};boundary=set(P)
    for a,b in edges(P):
     d=c.get(ek(a,b),0)*(1 if a<b else -1)
     value=(D[a]+d)%3
     if b in D:assert D[b]==value
     D[b]=value
    Q=deque(P)
    while Q:
     a=Q.popleft()
     for b in local[a]:
      if b in D:continue
      D[b]=D[a];Q.append(b)
    interiors=sorted(set(local)-boundary)
    for _ in range(7):
     moved=0
     for a in interiors:
      ct=Counter(D[b] for b in local[a]);best=ct.most_common(1)[0][0]
      if ct[best]>ct[D[a]]:D[a]=best;moved+=1
     if not moved:break
    for a,U in local.items():
     for b in U:
      if a<b and (a,b) not in self.oldE and (D[b]-D[a])%3:h[a,b]=(D[b]-D[a])%3
   assert all(sum(h.get(ek(a,b),0)*(1 if a<b else -1) for a,b in edges(S))%3==0 for S in self.F)
   return len(h)
  return min(extension(get_values(tuple(map(int,code)),tuple(map(int,pot)),pick))
             for code,pot in [('001','000000000000000'),('011','022222221111111'),
                              ('112','000022211110000'),('122','002211002211000')]
             for pick in (lambda q:0,lambda q:(len(q)-2)//2,lambda q:len(q)-2))
 def fill(self,kind,target):
  for n,P in enumerate(self.oldF):
   a,b=len(self.E),self.v
   sub=getattr(self,kind)(P,target)
   self.validate_disk(P,sub,len(self.E)-a,self.v-b)
   local=self.disk_graph(P,sub);self.assert_isometry(P,local);self.diskdata.append((P,local))
   self.F.extend(sub)
  assert len(self.E)-994-(self.v-904)==len(self.F)-180
  print(kind,target,'V/E/F',self.v,len(self.E),len(self.F),'rX/rZ',self.v-1,len(self.E)-self.v-2,
        'X/Z maximum weights',max(self.deg.values()),max(map(len,self.F)),
        'old interior max deg',max(self.deg[v] for v in range(15,904)), 'X cocycle upper bound',self.x_witness(),flush=True)
  return self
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
 a=argparse.ArgumentParser();a.add_argument('spec',nargs='*',default=['exact22','wheel14','wheel10','collar6']);a.add_argument('--export',action='store_true')
 o=a.parse_args();z_witness()
 for spec in o.spec:
  kind=spec.rstrip('0123456789');target=int(spec[len(kind):])
  R=Code().fill(kind,target)
  if o.export:R.write(spec+'_checks.json')
