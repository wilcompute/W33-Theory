"""Full modular certificate ground graph connectivity via pointer quotient and local rank edits."""
from selector_functions import *
F={frozenset((i,(i+a)%7,(i+3)%7)) for i in range(7) for a in (1,2)}
def orders(m):
 return [[(i+a)%7 for a in (base if not(m>>i&1) else (base[0],)+base[:0:-1])] for i in range(7)]
def encode(v):return int(np.asarray(v)@P)
alllive={}
for m in [7,11]:
 L,G,live=states(m)
 for a in range(1,7):
  for b in range(7):
   g=[(a*i+b)%7 for i in range(7)]
   m2=sum(1<<g[i] for i in range(7) if m>>i&1)
   Lo=orders(m2);inv=[{j:k for k,j in enumerate(row)} for row in Lo]
   vset=set();revset=set();Lrev=orders(127^m2);invrev=[{j:k for k,j in enumerate(row)} for row in Lrev]
   for z in live:
    v=np.zeros(7,int);vr=np.zeros(7,int)
    for i in range(7):
     v[g[i]]=inv[g[i]][g[L[i][int(p[z,i])]]]
     vr[g[i]]=invrev[g[i]][g[L[i][(int(p[z,i])-1)%6]]]
    vset.add(encode(v));revset.add(encode(vr))
   for mask,ss in [(m2,vset),(127^m2,revset)]:
    if mask in alllive:assert alllive[mask]==ss
    else:alllive[mask]=ss
assert len(alllive)==70 and sum(map(len,alllive.values()))==19992
# Project all certificate moves onto the exact pointer-state orientation graph.
indices={(m,z):i for i,(m,z) in enumerate((m,z) for m,S in sorted(alllive.items()) for z in sorted(S))}
rev=list(indices);parent=list(range(len(rev)));size=[1]*len(rev)
def find(i):
 while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
 return i
def union(i,j):
 a,b=find(i),find(j)
 if a==b:return
 if size[a]<size[b]:a,b=b,a
 parent[b]=a;size[a]+=size[b]
pointer_edges=0;flip_edges=0
for m,S in alllive.items():
 L=orders(m)
 for z in S:
  i=indices[m,z];v=p[z]
  for a,b in nexts(L,v):
   v2=v.copy();v2[a]=(v2[a]+1)%6;v2[b]=(v2[b]+1)%6;z2=encode(v2);assert z2 in S
   union(i,indices[m,z2]);pointer_edges+=1
  for a in range(7):
   m2=m^(1<<a)
   if m2 not in alllive:continue
   for r in range(6):
    v2=v.copy();v2[a]=r;z2=encode(v2)
    if z2 in alllive[m2]:union(i,indices[m2,z2]);flip_edges+=1
cc=Counter(find(i) for i in range(len(rev)))
# Local edit proof witness for difference constraints: r_b>=r_a+1 along chain;
# span <=Q-1 becomes r_first>=r_last-(Q-1).
def constraints(L,v,Q):
 out=[]
 for star in star_orders(L,v):
  out.extend((a,b,1) for a,b in zip(star,star[1:]))
  out.append((star[-1],star[0],-(Q-1)))
 return out
def valid(r,C):return all(r[b]-r[a]>=c for a,b,c in C)
def path(r,t,C):
 assert valid(r,C) and valid(t,C);r=r.copy();moves=0
 # decrease towards componentwise min, then increase to target.
 z=[min(a,b) for a,b in zip(r,t)];assert valid(z,C)
 while r!=z:
  for i in range(21):
   if r[i]<=z[i]:continue
   if all(r[b]-r[a]>c for a,b,c in C if b==i):
    r[i]-=1;moves+=1;assert valid(r,C);break
  else:raise AssertionError('tight decreasing cycle')
 while r!=t:
  for i in range(21):
   if r[i]>=t[i]:continue
   if all(r[b]-r[a]>c for a,b,c in C if a==i):
    r[i]+=1;moves+=1;assert valid(r,C);break
  else:raise AssertionError('tight increasing cycle')
 return moves
# finite prospective route test from arbitrary reachable modular schedules, using a real lift tracked directly.
rng=np.random.default_rng(200);Q=21;checks=0;maxsteps=0
for m in [7,11]:
 L=orders(m)
 for z in sorted(alllive[m]):
  v=p[z].copy();r=rank(L,v);assert r is not None
  for _ in range(100):
   es=nexts(L,v);e=es[int(rng.integers(len(es)))];i,j=e;v[i]=(v[i]+1)%6;v[j]=(v[j]+1)%6;r[eid(i,j)]+=Q
  C=constraints(L,v,Q);assert valid(r,C)
  target=rank(L,v);offset=min(r);target=[i+offset for i in target]
  mvs=path(r,target,C);maxsteps=max(maxsteps,mvs);checks+=1
print(json.dumps({'orientation_pointer_states':len(rev),'pointer_forward_edges':pointer_edges,'orientation_flip_edges_directed':flip_edges,'component_sizes':dict(Counter(cc.values())),'rank_edit_path_checks':checks,'max_rank_edit_steps_observed':maxsteps,'criterion':'full certificate ground connected iff projected graph connected, local rank-edit lemma as proof'},indent=2))
