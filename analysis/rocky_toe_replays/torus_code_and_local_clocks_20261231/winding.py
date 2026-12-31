#!/usr/bin/env python3
"""Prime-seven winding, critical-group Reed--Solomon and local charge tests."""
from itertools import combinations, permutations, product
from collections import Counter,deque
import math, json
from pathlib import Path
import numpy as np
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
P=7
def rref(a,p=P):
 a=np.array(a,dtype=int)%p; r=0;piv=[]
 for j in range(a.shape[1]):
  nz=np.flatnonzero(a[r:,j])
  if not len(nz):continue
  k=r+nz[0];a[[r,k]]=a[[k,r]]
  a[r]=a[r]*pow(int(a[r,j]),-1,p)%p
  for i in range(len(a)):
   if i!=r:a[i]=(a[i]-a[i,j]*a[r])%p
  piv.append(j);r+=1
  if r==len(a):break
 return a,piv
def rank(a,p=P):return len(rref(a,p)[1])
def null(a,p=P):
 a,piv=rref(a,p);out=[]
 for j in range(a.shape[1]):
  if j in piv:continue
  v=np.zeros(a.shape[1],int);v[j]=1
  for i,k in enumerate(piv):v[k]=-a[i,j]%p
  out.append(v)
 return np.array(out)
def inv(a,p=P):
 a=np.array(a,int);n=len(a)
 b,piv=rref(np.hstack([a,np.eye(n,dtype=int)]),p)
 assert piv==list(range(n)) and np.array_equal(b[:,:n],np.eye(n,dtype=int))
 return b[:,n:]
def snf(a):
 s=smith_normal_form(sp.Matrix(a.tolist()),domain=ZZ)
 return tuple(abs(int(s[i,i])) for i in range(min(s.shape)) if s[i,i])
def norm(v):
 v=np.asarray(v,dtype=int)%P
 if not np.any(v):return tuple(v)
 return tuple(v*pow(int(v[np.flatnonzero(v)[0]]),-1,P)%P)
def js(x):
 if isinstance(x,np.integer):return int(x)
 if isinstance(x,np.ndarray):return x.tolist()
 raise TypeError(type(x))
def main():
 A=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
 edges=[(p,7+a) for a,s in enumerate(A) for p in sorted(s)]
 adj=[[]for _ in range(14)]
 for u,v in edges:adj[u].append(v);adj[v].append(u)
 seen={0};queue=deque([0]);tree=set()
 while queue:
  u=queue.popleft()
  for v in adj[u]:
   if v not in seen:seen.add(v);queue.append(v);tree.add(tuple(sorted((u,v))))
 chords=[e for e in edges if e not in tree];idx={e:i for i,e in enumerate(chords)}
 B=np.zeros((14,21),int)
 for j,(u,v) in enumerate(edges):B[u,j]=1;B[v,j]=-1
 chi=[edges.index(e) for e in chords];ti=[j for j in range(21) if j not in chi]
 C=np.zeros((21,8),int)
 for k in range(8):
  v=np.eye(8,dtype=int)[k]
  y=sp.Matrix(B[:,ti].tolist()).gauss_jordan_solve(sp.Matrix((-B[:,chi]@v).tolist()))[0]
  C[chi,k]=v;C[ti,k]=np.array(y,dtype=int).ravel()
 assert not np.any(B@C)
 G=C.T@C;Lap=B@B.T
 assert snf(G)==(1,1,1,7,7,7,7,21) and snf(Lap[1:,1:])==(1,)*8+(7,)*4+(21,)
 N=null(G).T
 assert N.shape==(8,5) and not np.any(G@N%7)
 def canon(v):
  v=tuple(v);w=v[::-1]
  return min([v[i:]+v[:i] for i in range(len(v))]+[w[i:]+w[:i] for i in range(len(w))])
 darts=[(u,v)for u in range(14)for v in adj[u]];di={x:i for i,x in enumerate(darts)}
 nexts=[[di[(v,adj[v][(adj[v].index(u)+sgn)%3])] for u,v in darts] for sgn in [1,-1]]
 T={}
 for bits in range(1<<14):
  perm=[nexts[(bits>>v)&1][i] for i,(u,v) in enumerate(darts)]
  seen=set();loops=[]
  for i in range(42):
   if i in seen:continue
   c=i;path=[]
   while c not in seen:seen.add(c);path.append(darts[c][0]);c=perm[c]
   if len(path)!=6:break
   loops.append(canon(path))
  if len(loops)==7:T.setdefault(tuple(sorted(loops)),[]).append(bits)
 assert len(T)==8 and all(len(x)==2 for x in T.values())
 T=sorted(T)
 def pathvec(path):
  x=np.zeros(8,int)
  for u,v in zip(path,path[1:]):
   e=tuple(sorted((u,v)))
   if e in idx:x[idx[e]]+=1 if u<7 else -1
  return x
 F=np.array([[pathvec(list(c)+[c[0]]) for c in t] for t in T])
 assert all(snf(x)==(1,)*6 for x in F)
 W=np.array([[list(map(int,b)) for b in sp.Matrix(f).nullspace()] for f in F],int)
 assert not np.any(np.einsum('tij,tkj->tik',F,W))
 Y=[]
 for w in W:
  v=N.T@w.T%7;assert rank(v)==1
  Y.append(np.array(norm(next(x for x in v.T if np.any(x)))))
 Y=np.array(Y).T
 quotient={k:dict(Counter(rank(Y[:,s]) for s in combinations(range(8),k))) for k in range(1,9)}
 assert all(quotient[k]=={min(k,5):math.comb(8,k)} for k in range(1,9))
 # Construct explicit projective transform to normal rational quartic
 def curve(t):
  return np.array([pow(t,i,7) for i in range(5)] if t!=7 else [0,0,0,0,1])
 R=Y[:,:5];a=inv(R)@Y[:,5]%7
 assert np.all(a)
 matches=[]
 for rest in permutations(range(2,7)):
  tags=(0,1,7)+rest
  Z=np.array([curve(t) for t in tags]).T
  b=inv(Z[:,:5])@Z[:,5]%7
  U=Z[:,:5]@np.diag([int(b[i])*pow(int(a[i]),-1,7)%7 for i in range(5)])@inv(R)%7
  if all(norm(U@Y[:,i])==norm(Z[:,i]) for i in range(8)):matches.append((tags,U))
 assert len(matches)==1
 tags,U=matches[0]
 # Match the actual Heawood automorphisms to all Mobius maps in these tags.
 coll=[]
 for p in permutations(range(7)):
  ss=[{p[x] for x in a} for a in A]
  if all(a in A for a in ss):coll.append(p+tuple(7+A.index(a) for a in ss))
 BS=[{j for j,aa in enumerate(A) if u in aa} for u in range(7)]
 pol=next(tuple(7+j for j in p)+tuple(BS.index({p[x]for x in aa})for aa in A) for p in permutations(range(7)) if all({p[x]for x in aa}in BS for aa in A))
 full=coll+[tuple(pol[x]for x in p)for p in coll]
 acts={tuple(T.index(tuple(sorted(canon([p[u]for u in face])for face in t)))for t in T)for p in full}
 mob=set()
 for a,b,c,d in product(range(7),repeat=4):
  if (a*d-b*c)%7==0:continue
  perm=[]
  for t in tags:
   x,y=(t,1) if t!=7 else (1,0)
   nx,ny=(a*x+b*y)%7,(c*x+d*y)%7
   nt=nx*pow(ny,-1,7)%7 if ny else 7
   perm.append(tags.index(nt))
  mob.add(tuple(perm))
 assert acts==mob and len(mob)==336

 def cr(t):
  # homogeneous coordinates for affine t, infinity
  pts=[(i,1) if i!=7 else (1,0) for i in t]
  det=lambda i,j:(pts[i][0]*pts[j][1]-pts[i][1]*pts[j][0])%7
  return det(0,2)*det(1,3)*pow(det(0,3)*det(1,2)%7,-1,7)%7
 # all codewords (5 scalar information directions) and exact weights
 code=Counter()
 for a in product(range(7),repeat=5):
  code[int(np.count_nonzero(np.array(a)@Y%7))]+=1
 assert min(i for i in code if i)>0 and code[4]==420
 # all 70 annihilator projective lines, local charges and cross-ratio types
 rec=[]; class_stats={}
 near=[(i,j)for i,j in combinations(range(21),2) if set(edges[i])&set(edges[j])]
 def local_ranks(c):
  e=np.eye(21,dtype=int)
  one=[e[i]for i in range(21) if c[i]==0]
  unit=one+[e[i]+s*e[j]for i,j in near for s in [1,-1] if (c[i]+s*c[j])%7==0]
  cost3=unit+[a*e[i]+b*e[j]for i,j in near for a,b in product([-2,-1,1,2],repeat=2) if abs(a)+abs(b)==3 and (a*c[i]+b*c[j])%7==0]
  weighted=one+[c[j]*e[i]-c[i]*e[j]for i,j in near if c[i] and c[j]]
  def rr(vec):return rank(np.array(vec).reshape(-1,21)@C)
  return rr(one),rr(unit),rr(cost3),rr(weighted)
 for s in combinations(range(8),4):
  w=W[list(s)].reshape(-1,8)
  ns=null(w);assert ns.shape==(1,8)
  n=np.array(norm(ns[0]));assert not np.any(G@n%7)
  c=C@n%7;assert not np.any(B@c%7)
  # exact scalar potential modulo 7; tree reconstruction plus all off-tree bonds
  phi=np.zeros(14,int)
  todo=[0];visited={0}
  for u in todo:
   for v in adj[u]:
    if v in visited or tuple(sorted((u,v))) not in tree:continue
    e=edges.index(tuple(sorted((u,v))));phi[v]=(phi[u]-(1 if u<7 else -1)*c[e])%7
    visited.add(v);todo.append(v)
  assert np.array_equal(B.T@phi%7,c) and not np.any(Lap@phi%7)
  rows=next(list(ss) for ss in combinations(range(8),5) if rank(N[list(ss)])==5)
  alpha=inv(N[rows])@n[rows]%7
  assert np.array_equal(N@alpha%7,n)
  assert np.count_nonzero(alpha@Y%7)==4 and set(np.flatnonzero(alpha@Y%7==0))==set(s)
  x=cr([tags[i]for i in s]);typ='harmonic' if x in (2,4,6) else 'equianharmonic'
  assert x in (2,3,4,5,6)
  invariant=snf(w)
  assert invariant==((1,)*7 if typ=='harmonic' else (1,)*7+(7,))
  rr=local_ranks(c)
  rec.append(dict(half=s,tag_half=[tags[i]for i in s],cross_ratio=x,type=typ,smith=invariant,normal=n,physical_charge=c,harmonic_potential=phi,RS_evaluation=alpha@Y%7,local_ranks=rr))
  class_stats.setdefault(typ,Counter())[(int(np.count_nonzero(c)),rr)]+=1
 # local unit translations; shortest paths in electric chord space up to 3
 steps=np.r_[C,-C]%7;lookup={}
 for j,step in enumerate(steps):lookup.setdefault(tuple(step),[]).append(j)
 zero=(0,)*8;dist={zero:0};prev={};front=[zero]
 for d in range(1,4):
  new=[]
  for v in front:
   for j,a in enumerate(steps):
    k=tuple((np.asarray(v)+a)%7)
    if k not in dist:dist[k]=d;prev[k]=(v,j);new.append(k)
  front=new
 fields=[{tuple((a*w[0]+b*w[1])%7)for a,b in product(range(7),repeat=2)} for w in W]
 assert all(len(s)==49 for s in fields)
 counts=Counter()
 sample=None
 for r in rec:
  n=r['normal'];s=set(r['half'])
  for k,fs in enumerate(fields):
   if k in s:continue
   dmin=min(dist[q] for q in fs if q in dist and np.dot(q,n)%7)
   counts[(r['type'],dmin)]+=1
   if sample is None and r['type']=='equianharmonic':
    q=min(x for x in fs if dist.get(x,999)==dmin and np.dot(x,n)%7)
    path=[];cur=q
    while cur!=zero:
     v,j=prev[cur];path.append(j);cur=v
    path=path[::-1]
    # physical energy at fixed chart through one shortest sequence
    def efield(f):
     e=0.
     for frow in F[k]:
      ph=2*np.pi*(frow@np.asarray(f)%7)/7
      e-=np.sqrt(1+.5+ .5*np.cos((2*np.pi*np.arange(3)+ph)/3)).sum()
     return float(e)
    v=np.zeros(8,int);ener=[]
    e0=efield(v)
    for j in path[:-1]:
     v=(v+steps[j])%7;ener.append(efield(v)-e0)
    assert min(ener)>0
    hist=[]
    for a,b in product(range(len(steps)),repeat=2):
     rem=tuple((np.asarray(q)-steps[a]-steps[b])%7)
     for j in lookup.get(rem,[]):
      e1=efield(steps[a])-e0;e2=efield((steps[a]+steps[b])%7)-e0
      assert e1>0 and e2>0
      hist.append(1/(e1*e2))
    assert hist
    sample=dict(history_count=len(hist),full_leading_coefficient=sum(hist),half=r['half'],fifth_chart=k,field=q,charge=int(np.dot(q,n)%7),path=[dict(edge=edges[j%21],sign=1 if j<21 else -1) for j in path],intermediate_energy=ener,normalized_shortest_path_contribution=1/math.prod(ener))
 assert counts=={('harmonic',3):168,('equianharmonic',3):112}
 res=dict(cycle_gram=G,critical_group_smith=snf(G),critical_group_order=int(sp.Matrix(G).det()),bicycle_radical_basis=N,quotient_points=Y,quotient_rank_census=quotient,torus_tags=['inf' if t==7 else t for t in tags],projective_NRC_transform=U,mobius_graph_action_count=len(mob),RS_weight_enumerator=code,partitions=rec,
          local_class_statistics={k:{str(key):val for key,val in sorted(v.items())}for k,v in class_stats.items()},vertex_edge_pairs_classification={'harmonic':42,'equianharmonic':28},five_chart_local_tunnelling_minimum={str(k):v for k,v in sorted(counts.items())},sample=sample,shortest_path_ball_sizes={d:sum(x==d for x in dist.values())for d in range(4)})
 Path(__file__).with_suffix('.json').write_text(json.dumps(res,indent=2,default=js)+'\n')
 print('winding: all 70 charges in bicycle radical, extended RS(8,5,4), classes',class_stats,'fifth-chart:',counts)
 print('sample',sample)
if __name__=='__main__':main()
