import collections,itertools,json
from pascal_hodge import T,Cs,K12,orient
def edge(a,b):return tuple(sorted((a,b)))
def edges(F):return sorted({edge(a,b) for f in F for a,b in zip(f,f[1:]+f[:1])})
def validate(F):
 F=orient(F);V=set(sum(map(list,F),[]));E=edges(F);links={}
 for v in V:
  link={}
  for f in F:
   if v in f:
    j=f.index(v);a,b=f[(j+1)%3],f[(j+2)%3];assert a not in link;link[a]=b
  c=[next(iter(link))]
  while link[c[-1]]!=c[0]:
   a=link[c[-1]];assert a not in c;c.append(a)
  assert len(c)==len(link);links[v]=link
 chi=len(V)-len(E)+len(F);assert chi%2==0
 return dict(V=len(V),E=len(E),F=len(F),genus=(2-chi)//2),F,links
def rref(rows):
 P={}
 for row in rows:
  for k in sorted(P,reverse=True):
   if row>>k&1:row^=P[k]
  if row:P[row.bit_length()-1]=row
 return P
def nontrivial_cycle(F):
 E=edges(F);idx={e:i for i,e in enumerate(E)}
 def chain(c):return sum(1<<idx[edge(a,b)] for a,b in zip(c,c[1:]+c[:1]))
 P=rref(chain(f) for f in F)
 def nonzero(c):
  x=chain(c)
  for k in sorted(P,reverse=True):
   if x>>k&1:x^=P[k]
  return x!=0
 V=sorted(set(sum(map(list,F),[])));adj={x:set() for x in V}
 for a,b in E:adj[a].add(b);adj[b].add(a)
 # Prefer shortest triangles when one is available.
 for a,b,c in itertools.combinations(V,3):
  if b in adj[a] and c in adj[b] and a in adj[c] and nonzero((a,b,c)):return (a,b,c)
 # Any spanning-tree fundamental cycle with nonzero H1 class suffices.
 parent={V[0]:None};Q=[V[0]]
 for a in Q:
  for b in sorted(adj[a]):
   if b not in parent:parent[b]=a;Q.append(b)
 def path(a):
  p=[]
  while a is not None:p.append(a);a=parent[a]
  return p
 for a,b in E:
  if parent[a]==b or parent[b]==a:continue
  A=path(a);B=path(b);k=next(x for x in A if x in B)
  c=tuple(A[:A.index(k)+1]+B[:B.index(k)][::-1])
  if len(c)>=3 and nonzero(c):return c
 raise ValueError('no nontrivial cycle')
def cut(F,c):
 before,F,links=validate(F);V=set(sum(map(list,F),[]));new={v:max(V)+1+i for i,v in enumerate(c)};side={}
 for i,v in enumerate(c):
  a=c[i-1];b=c[(i+1)%len(c)];arc=set();t=a
  while t!=b:arc.add(t);t=links[v][t]
  side[v]=arc
 out=[]
 for f in F:
  row=[]
  for i,v in enumerate(f):
   if v in side and f[(i+1)%3] in side[v]:row.append(new[v])
   else:row.append(v)
  out.append(tuple(row))
 # Boundary oriented edges are cancelled by caps. Cone if >3.
 ed=collections.Counter((a,b) for f in out for a,b in zip(f,f[1:]+f[:1]))
 bd={(a,b) for a,b in ed if (b,a) not in ed};assert len(bd)==2*len(c)
 loops=[]
 while bd:
  a,b=next(iter(bd));loop=[a,b];bd.remove((a,b))
  while b!=a:
   opts=[(x,y) for x,y in bd if x==b];assert len(opts)==1
   x,b=opts[0];bd.remove((x,b))
   if b!=a:loop.append(b)
  loops.append(loop)
 assert len(loops)==2 and all(len(x)==len(c) for x in loops)
 capnext=max(new.values())+1
 caps=[]
 for loop in loops:
  if len(loop)==3:caps.append(tuple(reversed(loop)))
  else:
   caps.extend((b,a,capnext) for a,b in zip(loop,loop[1:]+loop[:1]));capnext+=1
 out+=caps
 after,out,_=validate(out);assert before['genus']-after['genus']==1
 # Reverse surgery: remove cap faces, merge duplicated vertices.
 capsets={tuple(sorted(t)) for t in caps};inv={x:v for v,x in new.items()}
 back=[tuple(inv.get(x,x) for x in t) for t in out if tuple(sorted(t)) not in capsets]
 assert sorted(map(lambda t:tuple(sorted(t)),back))==sorted(map(lambda t:tuple(sorted(t)),F))
 return out,dict(cycle=c,duplicate_labels=new,cap_faces=caps,before=before,after=after)
def contract(F):
 before,F,links=validate(F);V=set(links)
 for a,b in edges(F):
  common=set(links[a])&set(links[b])
  opp={next(x for x in f if x not in (a,b)) for f in F if a in f and b in f}
  if common!=opp:continue
  Q=[tuple(a if v==b else v for v in f) for f in F if not(a in f and b in f)]
  try:after,Q,_=validate(Q)
  except (AssertionError,KeyError,ValueError):continue
  if after['genus']==0 and after['V']==before['V']-1:
   old=[f for f in F if b in f];changed={tuple(sorted(a if x==b else x for x in f)) for f in old if a not in f}
   back=[f for f in Q if tuple(sorted(f)) not in changed]+old
   assert sorted(map(lambda t:tuple(sorted(t)),back))==sorted(map(lambda t:tuple(sorted(t)),F))
   return Q,dict(edge=[a,b],original_incident_faces=old,replacement_face_keys=sorted(changed))
 raise ValueError('no legal edge contraction')
def run(F):
 rec=[];before,F,_=validate(F)
 while before['genus']:
  c=nontrivial_cycle(F);F,r=cut(F,c);rec.append(r);before=r['after']
 steps=[]
 while before['V']>4:
  F,e=contract(F);after,F,_=validate(F);steps.append(dict(receipt=e,after=after));before=after
 assert before==dict(V=4,E=6,F=4,genus=0)
 return dict(cuts=rec,contractions=steps,final=F)
print(json.dumps(dict(Cs=run(Cs),K12=run(K12)),indent=2))
