"""Finite Heawood geometry and local route operators; shared verifier definitions."""
import itertools as it
import numpy as np
from collections import deque
import math
V=[x for x in it.product(range(2),repeat=3)if any(x)]
EDGES=[(i,7+j)for i,a in enumerate(V)for j,b in enumerate(V)if sum(x*y for x,y in zip(a,b))%2==0]
EI={e:i for i,e in enumerate(EDGES)}
FLAG=EDGES[0]
def tree(edges):
 roots=list(range(14));out=[]
 def f(x):
  while roots[x]!=x:x=roots[x]
  return x
 for i in edges:
  a,b=map(f,EDGES[i])
  if a!=b:roots[a]=b;out.append(i)
 return out
def adj(edges):
 A=[[]for i in range(14)]
 for j in edges:
  a,b=EDGES[j];A[a].append((b,j,1));A[b].append((a,j,-1))
 return A
A=adj(range(21))
def canonical(c):
 r=c[::-1]
 return min(*(c[i:]+c[:i] for i in range(len(c))),*(r[i:]+r[:i]for i in range(len(c))))
def hexagons():
 out=set()
 for root in range(14):
  def walk(x,L):
   if len(L)==6:
    if any(y==root for y,_,_ in A[x]):out.add(canonical(tuple(L)))
    return
   for y,_,_ in A[x]:
    if y not in L:walk(y,L+[y])
  walk(root,[root])
 return sorted(out)
HEX=[c for c in hexagons()if not set(c)&set(FLAG)]
CORE=[i for i,e in enumerate(EDGES)if not set(e)&set(FLAG)]
TREE=tree(CORE+[i for i in range(21)if i not in CORE])
CORE_CH=[i for i in CORE if i not in TREE]
RES=[i for i in range(21)if i not in TREE and i not in CORE]
CH=CORE_CH+RES
assert len(HEX)==12 and len(CORE_CH)==5 and len(RES)==3
assert RES==[2,10,12] and CORE_CH==[11,14,17,19,20]
def word(c):
 out=[]
 for u,v in zip(c,c[1:]+c[:1]):
  j=EI[tuple(sorted((u,v)))]
  if j in CH:out.append((CH.index(j)+1)*(1 if u<v else -1))
 return tuple(out)
def path(a,b):
 T=adj([i for i in range(21)if i not in RES]);d={a:None};Q=[a]
 for u in Q:
  if u==b:break
  for v,_,_ in T[u]:
   if v not in d:d[v]=u;Q.append(v)
 out=[b]
 while out[-1]!=a:out.append(d[out[-1]])
 return list(reversed(out))
def residual_route(w):
 E=[EDGES[RES[abs(j)-1]][::1 if j>0 else -1]for j in w]
 anchor=E[0][0];P=[anchor]
 for u,v in E:P+=path(P[-1],u)[1:];P.append(v)
 P+=path(P[-1],anchor)[1:]
 assert P[-1]==P[0]
 # core letters may appear, residual letters exact
 assert tuple(j-5 if j>0 else j+5 for j in word(tuple(P[:-1])) if abs(j)>5)==tuple(w)
 return tuple(P[:-1])
COM=[residual_route((i,j,-i,-j))for i,j in it.combinations((1,2,3),2)]
assert [len(c)for c in COM]==[18,18,18]
REL=HEX+COM
def perm(c,P):
 q=np.arange(len(P[0]));inv=[np.argsort(x)for x in P]
 for u,v in zip(c,c[1:]+c[:1]):
  j=EI[tuple(sorted((u,v)))];q=(P[j]if u<v else inv[j])[q]
 return q
def wordperm(w,P):
 p=len(P[0]);I=np.arange(p);x=I.copy()
 for j in w:
  t=P[CH[abs(j)-1]];x=(t if j>0 else np.argsort(t))[x]
 return x
def defects(P):
 I=np.arange(len(P[0]))
 return [int(np.count_nonzero(perm(c,P)!=I))for c in REL]
def lift(P):
 p=len(P[0]);I=np.arange(p);E=[]
 for j,(a,b) in enumerate(EDGES):
  E.extend(zip(a*p+I,b*p+P[j]))
 return np.array(E,dtype=int)
def adjacency(P):
 p=len(P[0]);E=lift(P);A=np.zeros((14*p,14*p),float)
 A[E[:,0],E[:,1]]=A[E[:,1],E[:,0]]=1
 assert np.all(A.sum(axis=1)==3)
 return A
def native_aux(eigenvalues):
 a=np.asarray(eigenvalues);p=len(a)//14
 assert len(a)==14*p
 n=-.5*np.sqrt(1+a*a/4).sum()
 q=-np.sqrt(1+16*np.maximum(0,3-a)).sum()-7*p
 return float(n),float(q)
def physical_parent(P,kind):
 p=len(P[0]);E=lift(P);N=14*p
 if kind=='native':
  K=np.diag(np.r_[np.ones(7*p),-np.ones(7*p)])
  K[E[:,0],E[:,1]]=K[E[:,1],E[:,0]]=-.5
  sheets=np.tile(np.arange(p),14)
 elif kind=='aux':
  K=np.diag(np.r_[np.ones(N),-np.ones(21*p)])
  r=N+np.arange(21*p)
  K[r,E[:,0]]=K[E[:,0],r]=4
  K[r,E[:,1]]=K[E[:,1],r]=-4
  # each midpoint carries the source sheet label, even when that matching varies
  sheets=np.tile(np.arange(p),35)
 else:raise ValueError(kind)
 return K,sheets
def negtrace(H):return float(np.minimum(np.linalg.eigvalsh(H),0).sum())
def cycle_lengths(q):
 vis=set();out=[]
 for a in range(len(q)):
  if a in vis:continue
  n=0;x=a
  while x not in vis:vis.add(x);n+=1;x=int(q[x])
  out.append(n)
 return out
def ring_energy(m,n,h=40):
 return float(-np.sqrt(1+4*h*h*np.cos(np.pi*np.arange(m*n)/(m*n))**2).sum())
def route_penalty(P,h=40):
 # subtract perfect closure separately; stable against large constant offsets
 E=0.;D=0
 for c in REL:
  m=len(c)//2
  q=perm(c,P)
  for n in cycle_lengths(q):
   if n>1:E+=ring_energy(m,n,h)-n*ring_energy(m,1,h);D+=n
 assert D==sum(defects(P))
 return float(E),D
def flat(a,p):
 I=np.arange(p);P=[I.copy()for _ in EDGES]
 for k,x in zip(RES,a):P[k]=(I+x)%p
 return P
def normal(p):
 return np.array([(0,)*j+(1,)+tail for j in range(3)for tail in it.product(range(p),repeat=2-j)],int)
def bloch(k):
 k=np.asarray(k);shape=k.shape[:-1];k=k.reshape(-1,3)
 B=np.zeros((len(k),7,7),complex)
 for i,(u,v)in enumerate(EDGES):
  B[:,u,v-7]=np.exp(1j*k[:,RES.index(i)])if i in RES else 1
 s=np.linalg.svd(B,compute_uv=False)
 n=-np.sqrt(1+s*s/4).sum(axis=1)
 aux=-(np.sqrt(1+16*np.maximum(0,3-s))+np.sqrt(1+16*(3+s))).sum(axis=1)-7
 return n.reshape(shape),aux.reshape(shape)
def nonbacktracking_words(L):
 # rooted oriented closed edge words, cyclic nonbacktracking.
 for root in range(14):
  def walk(x,prev,path):
   if len(path)==L:
    if root!=prev and x!=path[1] and any(y==root for y,_,_ in A[x]):yield tuple(path)
    return
   for y,_,_ in A[x]:
    if y!=prev:yield from walk(y,x,path+[y])
  yield from walk(root,None,[root])
